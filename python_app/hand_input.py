"""One independently reconnecting serial reader per assigned hand."""

from __future__ import annotations

import threading
import time
from dataclasses import dataclass, field

import serial

from arduino import BAUD_RATE, parse_line
from config import RECONNECT_INTERVAL_SECONDS, SERIAL_TIMEOUT_SECONDS
from records import BpmReading, Sample

@dataclass
class HandInput:
    port: str
    stop: threading.Event = field(default_factory=threading.Event)
    connection_segment: int = 0
    last_sample_at: float | None = None
    raw_adc: int | None = None
    latest_bpm: tuple[int, str, float] | None = None
    last_locked_bpm: tuple[int, float] | None = None
    zero_since: float | None = None
    status: str = "Connecting…"
    samples: list[Sample] = field(default_factory=list)
    bpm_readings: list[BpmReading] = field(default_factory=list)

    @property
    def streaming(self) -> bool:
        return self.last_sample_at is not None

    def read(self, events) -> None:
        """Own the port on this thread and retry only this hand's selected COM port."""
        while not self.stop.is_set():
            try:
                with serial.Serial(self.port, BAUD_RATE, timeout=0.25) as connection:
                    if self.stop.wait(2.0):
                        return
                    connection.reset_input_buffer()
                    last_gsr = time.monotonic()
                    i2c_logged = False
                    while not self.stop.is_set():
                        data = connection.readline()
                        now = time.monotonic()
                        if data:
                            try:
                                kind, *payload = parse_line(data.decode("ascii"))
                            except ValueError:
                                events.put((self, "bad_line", now, ()))
                            else:
                                if kind == "gsr":
                                    last_gsr = now
                                if kind != "comment":
                                    events.put((self, kind, now, payload))
                                elif not i2c_logged and payload[0].startswith("i2c "):
                                    events.put((self, "i2c", now, payload))
                                    i2c_logged = True
                        if now - last_gsr >= SERIAL_TIMEOUT_SECONDS:
                            raise TimeoutError("No GSR data")
            except (OSError, serial.SerialException) as error:
                if not self.stop.is_set():
                    events.put((self, "lost", time.monotonic(), (str(error),)))
            self.stop.wait(RECONNECT_INTERVAL_SECONDS)
