<div align="center">

# 🔓 Breach Protocol Solver

*A brute-force solver for the Cyberpunk 2077 hacking minigame. Load the code matrix, set your rewards, and find the highest-scoring path through the buffer.*

</div>

<br>

## 🎯 Purpose of the project

This project is intended to:

- 🧠 Practice algorithm strategy by solving Breach Protocol with a brute-force search.

---

## 🗂️ Project layout

- 🐍 `main.py` — command-line solver in Python.
- 🖥️ `index.html` — web UI for desktop and mobile, with the solver rewritten in JavaScript.

---

## ▶️ Run the solver

### ⌨️ Command line

Only Python 3 is needed, with no extra packages:

```bash
python main.py
```

Enter the following when prompted:

1. Buffer size.
2. Matrix width and height.
3. Matrix rows, with tokens in uppercase and separated by single spaces.
4. Number of sequences, then each sequence and its reward.

The program prints the best path, its coordinates as `(row, column)` counted from 0, and the best reward.

### 🌐 Web UI

Open `index.html` in a browser. It runs entirely in the browser, so it also works on GitHub Pages without a server.

1. Select the buffer size (2 to 12).
2. Type or paste the code matrix.
3. Add your sequences and their rewards.
4. Select **Solve**.

Input is uppercased and spaced into tokens automatically. The path is highlighted on the matrix, next to the best reward and the matching sequences.

---

## ⚙️ How it works

### 🧩 Rules

- A token is 2 characters, using digits or uppercase letters.
- A path starts at any token in the first row.
- Moves then alternate between vertical and horizontal.
- Each cell can be used only once.
- The path is at most as long as the buffer.

### 🔍 Search

- The solver explores paths recursively and keeps the one with the highest reward.
- A sequence scores when its tokens appear consecutively in the path.
- A sequence that appears more than once scores each time.
- The web UI skips branches that cannot beat the current best. It stops after 10 seconds and shows the best path found so far.

---

## 🧪 Example

Buffer size `4`, with this matrix:

```text
7A 55 E9 E9 1C 55
55 7A 1C 7A E9 55
55 1C 1C 55 E9 BD
BD 1C 7A 1C 55 BD
BD 55 BD 7A 1C 1C
1C 55 55 7A 55 7A
```

| Sequence      | Reward |
| ------------- | -----: |
| `BD E9 1C`    |     15 |
| `BD 7A BD`    |     20 |
| `BD 1C BD 55` |     30 |

The best reward is **20**, from the path `7A BD 7A BD`.

---

## 🤖 AI usage

Claude assisted with:

- Web UI

---

<sub>Inspired by IF2211 Algorithm Strategy - Project #1</sub>