# Polygraph exhibit

A science-museum exhibit that records skin conductance (GSR) and heart rate from both hands of one visitor. Two Arduino boards, each connected to its own GSR electrodes and MAX30102 heart-rate sensor, stream over USB to the Windows app. The app aligns both hands with the same question marks and saves the data as CSVs and a graph. The signals illustrate physiological responses during an examination.

## Repository layout

- [arduino/polygraph/](arduino/polygraph/): the exhibit firmware (GSR at 500 Hz plus the heart-rate detector). [arduino/legacy/](arduino/legacy/) holds older standalone sketches, kept for reference.
- [python_app/](python_app/): the operator's desktop app.
- [docs/](docs/): the full documentation.

## Quick start

1. Upload the same firmware to each Arduino. Follow the [wiring and upload guide](arduino/polygraph/README.md).
2. Download the Windows ZIP from **Releases**, extract it, and open `polygraph-v1.5-windows.exe`. To run from source with Python 3.14, open PowerShell in the project folder and run:

   ```
   py -3.14 -m pip install -r python_app/requirements.txt
   py -3.14 python_app/main.py
   ```

3. Close Arduino Serial Monitor. Plug in one board at a time and click **Refresh COM ports** to identify each new port. Assign **Right hand** and **Left hand**, click **Apply assignments**, and check that both hands show live GSR.
4. Enter the subject name, answer the two setup questions, and start the examination. The first three baseline questions are untimed. The countdown starts when question 4 appears. The app records baseline answers as Truth and starts operator review at question 4.

Recordings are saved to `python_app/measurements/` when running from source, or to `measurements/` next to the executable. Each examination saves GSR and BPM CSVs for each hand and uses one shared timeline for the question marks. In the graph, use **Right / Left** to switch hands. Baseline marks are labelled in green.

## Documentation

Start at [docs/README.md](docs/README.md). It has a plain-language overview of the exhibit for museum staff and an index of the technical documents: the serial protocol, the saved CSV files, the GSR and heart-rate filters, and how to publish a release.
