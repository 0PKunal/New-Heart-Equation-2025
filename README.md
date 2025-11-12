<div align="center">

# New Heart Equation ❤️

Plot the classic heart curve — implicit and parametric — with Python.

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![VS Code](https://img.shields.io/badge/VS%20Code-Editor-blue.svg)](https://code.visualstudio.com/download)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## Overview

Heart Equation Visualizer is a small graphics project that renders a heart-shaped curve using NumPy and Matplotlib. It supports both the implicit form of the curve (as a filled contour) and the well-known parametric version.

---

### The Math

Used equation:

$$ y = |x|^{{2/3}} + 0.9\,\sin(kx)\sqrt{{3 - x^2}} $$

Implicit equation:

$$ (x^2 + y^2 - 1)^3 - x^2 y^3 = 0 $$

Parametric curve (optional overlay):

$$
\begin{aligned}
x(t) &= 16\,\sin^3 t,\\
y(t) &= 13\,\cos t - 5\,\cos 2t - 2\,\cos 3t - \cos 4t,\quad t \in [0, 2\pi]
\end{aligned}
$$

---

## Features

- Clean visualization of the implicit heart curve (filled region)
- Optional parametric heart overlay for comparison
- Two entry points: animated and interactive experiences
- Simple, readable Python code powered by NumPy + Matplotlib

---

## Getting Started

### Prerequisites

- *Python 3.8+*
- *pip*
- **NumPy** 
- **Matplotlib**

> **Note:** If you are using Anaconda, these libraries are already included, so no additional installation is required.

### Install Dependencies

```pwsh
python -m pip install --upgrade pip
pip install numpy matplotlib

```

### Run

Choose your preferred experience:

- Animated rendering
  ```pwsh
  python .\Heart_Animated.py
  ```

- Interactive view (e.g., pan/zoom via Matplotlib backend)
  ```pwsh
  python .\Heart_Interactive.py
  ```

> Note: On some systems you may need to select a Matplotlib backend that supports interactivity.

---

## Example Output

<p align="center">
  <img src="heart_curve.png" alt="Heart Curve Example" width="420">
  <br/>
  <em>Example rendering of the implicit heart</em>
  <br/>
  <!-- Optional demo GIF placeholder -->
  <!-- <img src="assets/heart_demo.gif" alt="Heart Demo" width="420"> -->
</p>

---

## Project Structure

```
├── Heart_Animated.py        # Animated heart visualization
├── Heart_Interactive.py     # Interactive heart visualization
├── heart_curve.png          # Example output image
├── LICENSE                  # MIT license
└── README.md                # You are here
```

---

## Contributing

Contributions, bug reports, and feature requests are welcome!

1. Fork the repo
2. Create a feature branch: `git checkout -b feat/your-idea`
3. Commit changes: `git commit -m "Add your idea"`
4. Push to branch: `git push origin feat/your-idea`
5. Open a Pull Request

*If you have ideas (e.g., new color themes, export options, or performance tweaks), feel free to open an issue first to discuss.*

---

## License

This project is available under the MIT License. See [LICENSE](LICENSE) for details.

---
> **Note:** This README.md file was generated with the assistance of AI. While every effort has been made to ensure accuracy and clarity, there may still be minor errors or inconsistencies. Users are encouraged to review the content carefully and make any necessary adjustments.
---

<div align="center">
  <p>Made with ❤️ by <a href="https://github.com/0PKunal">0PKunal</a></p>
  <p>If this project helped you, please give it a ⭐️</p>
</div>
