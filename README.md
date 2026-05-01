# ML-Based Branch Predictor

## Overview

This project implements and compares multiple CPU branch prediction techniques, including traditional hardware predictors and machine learning models. The goal is to predict whether a branch instruction will be taken or not based on its execution history.

Branch prediction is a critical component in modern processors to improve performance by reducing pipeline stalls. This project demonstrates how machine learning models, especially sequence models like LSTM, can capture complex branch behavior and outperform traditional approaches.

---

## Problem Statement

Modern CPUs use pipelining to execute instructions efficiently. When a branch instruction is encountered, the processor must predict the outcome before the condition is evaluated.

Incorrect predictions lead to:

* Pipeline flushes
* Wasted CPU cycles
* Reduced performance

Traditional predictors such as 2-bit counters and gshare rely on simple heuristics and limited history, making them less effective for complex or irregular branch patterns.

This project solves this problem by using machine learning to learn and predict branch behavior.

---

## Objective

* Simulate realistic branch execution patterns
* Implement traditional branch predictors
* Train machine learning models for prediction
* Compare accuracy across different techniques

---

## Project Structure

```id="h6w1k2"
branch-predictor/
│
├── data/
│   └── dataset.py                # Generate branch traces
│
├── features/
│   └── preprocessing.py          # Sliding window feature creation
│
├── models/
│   ├── two_bit.py                # 2-bit saturating counter
│   ├── gshare.py                 # GShare predictor
│   ├── logistic_model.py         # Logistic Regression
│   └── lstm_model.py             # LSTM model (PyTorch)
│
├── training/
│   └── train_lstm.py             # LSTM training loop
│
├── evaluation/
│   └── evaluate.py               # Accuracy calculation
│
├── inference/
│   └── predict.py                # Predict next branch outcome
│
├── utils/
│   └── plot_results.py           # Visualization
│
├── main.py                       # Entry point
├── requirements.txt
└── README.md
```

---

## Dataset

A synthetic dataset is generated to simulate real-world branch behavior.

### Patterns Included

* strongly_taken: mostly taken branches
* alternating: alternating patterns
* periodic_k: periodic behavior
* random: unpredictable patterns
* real_like: correlated random walk

Each sample uses:

* Input: last N branch outcomes (history)
* Output: next branch outcome

---

## Feature Engineering

A sliding window approach is used:

* History length = 8
* Converts sequence into supervised learning data

Example:
Input:  [1, 0, 1, 1, 0, 1, 0, 1]
Output: 1

---

## Models Implemented

### 1. 2-Bit Saturating Counter

* Finite state machine
* Simple hardware predictor

### 2. GShare Predictor

* Uses global history and XOR indexing
* Captures cross-branch correlation

### 3. Logistic Regression

* Machine learning baseline
* Learns linear relationships

### 4. LSTM (Deep Learning)

* Sequence model
* Captures long-term dependencies
* Handles complex patterns

---

## Training

* Data split: 80% train, 20% test
* Logistic Regression trained using scikit-learn
* LSTM trained using PyTorch
* Loss: Binary Cross Entropy
* Optimizer: Adam

---

## Evaluation Metric

* Accuracy (percentage of correct predictions)

---

## Results

Typical performance:

* 2-bit counter: ~80–85%
* GShare: ~85–88%
* Logistic Regression: ~88–90%
* LSTM: ~92–95%

LSTM performs best due to its ability to learn temporal dependencies.

---

## Output

Running the project generates:

1. Accuracy of all models
2. Training loss for LSTM
3. Visualization saved as:
   branch_predictor_results.png

Includes:

* Accuracy comparison chart
* LSTM training loss curve

---

## How to Run

### 1. Clone repository

git clone https://github.com/jyotipatthak/branch-predictor.git
cd branch-predictor

### 2. Create virtual environment

python -m venv venv
venv\Scripts\activate

### 3. Install dependencies

pip install -r requirements.txt

### 4. Run project

python main.py

---

## Inference Example

Input:
[1, 1, 0, 1, 1, 0, 1, 1]

Output:
Predicted next outcome: Taken (1)

---

## Applications

* CPU architecture design
* Compiler optimization
* Performance simulation
* Hardware-aware ML systems

---

## Future Improvements

* Use real hardware branch traces
* Add program counter (PC) features
* Explore transformer-based models
* Optimize for real-time inference

---

## Conclusion

This project demonstrates how machine learning, particularly sequence models, can significantly improve branch prediction accuracy. It highlights the limitations of traditional predictors and provides a data-driven alternative for modern CPU design.
