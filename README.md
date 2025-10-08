

### 🧠 **Password Security Analysis**

```markdown
# 🔐 Password Security Analysis

This mini-project analyzes password strength and common weaknesses using the **RockYou dataset** to identify trends in insecure password practices. The goal is to highlight vulnerabilities in password habits and promote better security hygiene through data-driven insights.

---

## 📊 Overview

Weak passwords remain one of the top causes of data breaches.  
This project explores:
- Most frequently used passwords
- Common password lengths
- Strength distribution (weak, medium, strong)
- Insights into user password behavior

---

## ⚙️ Tools and Libraries

- **Python**
- **Pandas**, **NumPy** – Data analysis
- **Matplotlib**, **Seaborn** – Data visualization
- **Regex (re)** – Password pattern analysis

---

## 🧩 Steps Performed

1. **Dataset Cleaning:**  
   Loaded the RockYou dataset and removed duplicates, nulls, and non-ASCII entries.  

2. **Password Strength Evaluation:**  
   Classified passwords into categories based on length, character mix (uppercase, lowercase, digits, symbols), and entropy.

3. **Visualization:**  
   - Bar chart of top 20 most common passwords  
   - Histogram for password length distribution  
   - Pie chart showing password strength ratio  

4. **Key Insights:**  
   - Most users prefer short, simple passwords (6–8 characters).  
   - Repeated use of weak patterns (e.g., “123456”, “qwerty”) is prevalent.  
   - Only a small percentage of passwords meet strong security standards.

---

## 🧠 Results

Visuals generated:
- `top_passwords.png`  <img width="800" height="500" alt="top_passwords" src="https://github.com/user-attachments/assets/c43b65c3-86e6-4317-b303-5f385ff91a59" />

- `length_distribution.png`  <img width="800" height="500" alt="length_distribution" src="https://github.com/user-attachments/assets/9b1481a3-38c5-4935-9963-51e19898abaa" />

- `password_strength_pie.png` <img width="500" height="500" alt="password_strength_pie" src="https://github.com/user-attachments/assets/f3c4e70e-970c-4fcc-b65e-31ee6617b3c4" />


These plots collectively demonstrate poor password hygiene and emphasize the need for stronger password policies and user education.

---

## 💡 Recommendations

- Enforce minimum password length (≥12 characters)
- Require mix of uppercase, lowercase, digits, and symbols
- Implement password blacklist for common credentials
- Promote multi-factor authentication (MFA)

---

## 📁 Project Structure

```

Password-Security-Analysis/
│
├── password_analysis.py
├── rockyou_sample.txt
├── top_passwords.png
├── length_distribution.png
├── password_strength_pie.png
└── README.md

```

