this prototype assumes ideal conditions.

Full documentation (serial protocol, saved CSV columns, GSR and heart-rate filters): [docs/](../docs/README.md).

Install dependencies with `pip install -r python_app/requirements.txt`, then run `python python_app/main.py`. Packaged Windows builds: [docs/releasing.md](../docs/releasing.md).

Examination settings are in `config.toml`. The Hebrew question sets are in `question_sets.py`. Restart the app after editing either file.

The setup screen requires both boards to stream and both setup questions to be answered before recording begins. Yes to age 18 or older selects the adult set. The chosen form of address selects the Hebrew wording. Recording begins immediately with three untimed baseline questions. The countdown starts when question 4 appears and covers the five questions in the selected set.

Examinations save to `python_app/measurements/` when run from source, or to `measurements/` beside the Windows executable. Each completed examination writes a voltage and BPM CSV for each hand, and the default graph image. Its answered questions and three timing marks are appended to the shared `questions.csv`. Questions 1–3 are baseline and 4–8 are the selected set. The two setup answers are omitted.

## During an examination

- **Marks**: for each question press Space or Enter (or click the button) when you **start** asking it (question start mark), again when you **finish** asking (question end mark), then the answer key (1, 2, 3, ...) when the subject answers (answer mark). The banner and the status line say which press comes next. Answer keys pressed before the end mark are ignored. All three times are saved.
- **Backspace** undoes an answer: it reopens the last answered question so it can be answered again (its start and end marks stay, its answer mark is cleared). It does not undo a Space press, so press Space carefully.
- **Since last answer**: the counter under the banner shows the time since the last answer mark. Wait until it says "ready" (`min_question_gap_seconds`) before you start the next question, so the skin conductance can recover. It is blank before the first answer and while a question is in progress.
- **Heart rate**: if the heart rate loses its lock, the last locked BPM stays on screen in grey, marked "(holding)", for up to `bpm_display_hold_seconds`. Only the screen holds it; the saved heart-rate data are exactly what the sensor sent. "No data" and a missing sensor show at once. Ask the subject to keep the hand with the heart-rate sensor still.

## Finishing and saving

- The examination finishes when the last question is answered, when the five-question countdown runs out, or with Finish examination (F, asks for confirmation). Answered baseline questions are saved as Truth and marked green as **Baseline question** on the graph. Truth/Lie review starts at question 4. If only baseline questions were answered, the app saves directly.
- After saving, the results screen shows the summary and the graph. **Home (H)** reconnects to the Arduino and goes back to the setup screen for the next examination; **Close (Esc)** quits.
- If no question was answered, nothing is saved and the app returns to the setup screen.
- Closing the window before the examination is finished discards it, after asking "The examination will be discarded. Quit anyway?".
- If `questions.csv` is open in Excel, the app asks you to close it and press Retry. Cancel saves the questions to a separate `<subject>_<date>_<time>_questions.csv` instead.

## Looking at a saved examination

**Open recording…** on the setup screen works without an Arduino. Open either hand's voltage CSV to see both hands when the other file is present. The Right / Left controls switch the signals on the same time axis and preserve the three question-mark check boxes. Older single-hand recordings can still be opened. Esc closes the recording window.

Letter shortcuts (H, F) go by the physical key, so they also work with a Hebrew keyboard layout active.

## Arduino connection

- Connect one board first, click **Refresh COM ports**, and assign the port to that hand. Connect the second board, refresh, assign its port, then click **Apply assignments**. Check the live GSR and BPM for each hand before starting.
- If one board disconnects, a warning appears and the other hand keeps recording. The disconnected hand is retried on its assigned COM port, so use the same USB socket when reconnecting.
- If both boards disconnect, the app pauses the session, its timers, and question controls. The first valid GSR reading from either assigned board resumes the session. The period when neither board was recording is excluded from the graph and question times.
- "End examination" in that window gives up on reconnecting and finishes the examination the same way as Finish examination (F): you go on to classify the answers and the data recorded so far are saved.
