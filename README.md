# SOFL-CoT: Structured Object-Oriented Formal Chain-of-Thought Prompting for Code Generation - Code & Data
This repository contains the implementation and dataset used in our paper:
**"SOFL-CoT: Structured Object-Oriented Formal Chain-of-Thought Prompting for Code Generation"**  
For further information, please refer to: [Github](https://github.com/Seansyx123/SOFL-CoT).

---

## 1. Project Description
This repository provides:
- The **Datasets** used in our experiments.
- The **Base Large Language Models** used in our experiments.
- The **Experimental Prompting** for reproducibility.

Our research introduces **Formal Method** into **Chain-of-Thought Prompting** for **Code Generation**, improving accuracy.

---

## 2. Directory Structure
```
├── Datasets/                
│   ├── HumanEval/            
│   ├── MBPP/         
│   ├── MBCPP/       
├── Base Large Language Models/             
│   ├── GPT/ 
│   ├── DeepSeek/ 
├── Experimental Prompting/              
│   ├── examples/       
├── Results/             
├── requirements.txt     
└── README.md            
```
---
## 3. Dataset
We use the **HumanEval dataset** for SOFL-CoT prompting.  
Download from [HumanEval repository](https://github.com/openai/human-eval) or use the provided preprocessed data in `Datasets/`.

We use the **MBPP dataset** for SOFL-CoT prompting.  
Download from [MBPP repository](https://github.com/google-research/google-research/tree/master/mbpp) or use the provided preprocessed data in `Datasets/`.

We use the **MBCPP dataset** for SOFL-CoT prompting.  
Download from [MBCPP repository](https://github.com/amazon-science/mxeval/tree/main/data/mbxp) or use the provided preprocessed data in `Datasets/`.

---

## 4. Requirements
Before running the code, install the required dependencies:
```bash
pip install -r requirements.txt
```
Main dependencies:
- openai==1.2.0
- torch==2.1.0
- transformers==4.35.0
- accelerate==0.22.0

---

## 5. Usage
### Calling Base Large Language Models
Run the following command to Call Base Large Language Models:
```bash
python Base Large Language Models/GPT/GPT.py --openai.api_key = "your-openai-api-key"
```

---

## 6. Reproducibility
To reproduce the experiments from our paper:

```bash
SOFL prompting examples at `Experimental Prompting/`.
```

---

## 7. Results

#### The Pass@k (%) of Prompting Approaches on Four Benchmarks

| LLMs                | Prompting           | HumanEval Pass@1 | HumanEval Pass@3 | HumanEval Pass@5 | MBPP Pass@1 | MBPP Pass@3 | MBPP Pass@5 | MBCPP Pass@1 | MBCPP Pass@3 | MBCPP Pass@5 |
|---------------------|--------------------|------------------|------------------|------------------|-------------|-------------|-------------|-------------|-------------|-------------|
| **gpt-4-turbo**    | Zero-shot prompting | 75.45           | 83.23           | 84.94           | 52.27       | 59.47       | 61.82       | 56.48       | 68.17       | 72.17       |
|                    | Few-shot prompting  | 76.22           | 86.18           | 88.26           | 52.51       | 61.71       | 64.88       | 57.11       | 69.13       | 72.84       |
|                    | CoT prompting       | 78.29           | 87.11           | 89.33           | 53.65       | 62.43       | 65.32       | 57.89       | 70.07       | 73.16       |
|                    | SCoT prompting      | 82.67           | 89.75           | 92.43           | 57.13       | 66.15       | 70.43       | 61.44       | 73.58       | 77.52       |
|                    | **SOFL-CoT prompting** | **84.18**    | **92.50**    | **93.99**    | **58.58**  | **68.52**  | **71.71**  | **64.91**  | **76.73**  | **78.20**  |
| **Relative Improvement** |  | **+1.82%**  | **+3.06%**  | **+1.68%**  | **+2.53%**  | **+3.58%**  | **+1.81%**  | **+5.64%**  | **+4.28%**  | **+0.87%**  |
| **gpt-3.5-turbo**  | Zero-shot prompting | 49.73           | 66.07           | 71.54           | 37.07       | 43.54       | 48.58       | 47.53       | 60.09       | 64.22       |
|                    | Few-shot prompting  | 52.47           | 69.32           | 74.1            | 40.00       | 49.82       | 53.13       | 52.58       | 63.03       | 66.11       |
|                    | CoT prompting       | 53.29           | 69.76           | 75.52           | 41.83       | 51.04       | 54.57       | 53.51       | 63.84       | 67.03       |
|                    | SCoT prompting      | 60.64           | 73.53           | 77.32           | 46.98       | 55.31       | 58.36       | 57.06       | 65.70       | 68.70       |
|                    | **SOFL-CoT prompting** | **63.89**    | **75.68**    | **79.67**    | **49.16**  | **58.20**  | **61.90**  | **58.36**  | **68.15**  | **70.75**  |
| **Relative Improvement** |  | **+5.35%**  | **+2.92%**  | **+3.03%**  | **+4.64%**  | **+5.22%**  | **+6.06%**  | **+2.27%**  | **+3.72%**  | **+2.98%**  |



For more details, please refer to our paper.

---

## 8. More Details
For further information, including additional data and code, please refer to: [Here](https://github.com/Seansyx123/SOFL-CoT).