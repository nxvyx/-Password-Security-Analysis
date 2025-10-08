import pandas as pd
import matplotlib.pyplot as plt
import string

# Load dataset (make sure passwords.txt is in the same folder)
with open("passwords.txt", "r", encoding="latin-1") as f:
    passwords = [line.strip() for line in f.readlines() if line.strip()]

df = pd.DataFrame(passwords, columns=["password"])

# Calculate stats
df["length"] = df["password"].apply(len)
df["only_digits"] = df["password"].str.isdigit()
df["only_alpha"] = df["password"].str.isalpha()
df["has_upper"] = df["password"].apply(lambda x: any(c.isupper() for c in x))
df["has_lower"] = df["password"].apply(lambda x: any(c.islower() for c in x))
df["has_digit"] = df["password"].apply(lambda x: any(c.isdigit() for c in x))
df["has_symbol"] = df["password"].apply(lambda x: any(c in string.punctuation for c in x))

# Top 10 most common passwords
top10 = df["password"].value_counts().head(10)
print("Top 10 Passwords:\n", top10)

# Weak passwords (shorter than 8 chars OR only digits/letters)
weak = df[(df["length"] < 8) | (df["only_digits"]) | (df["only_alpha"])]

print(f"\nTotal passwords: {len(df)}")
print(f"Weak passwords: {len(weak)} ({len(weak)/len(df)*100:.2f}%)")

# 📊 Visualizations
plt.figure(figsize=(8,5))
top10.plot(kind="bar", color="skyblue")
plt.title("Top 10 Most Common Passwords")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_passwords.png")
plt.close()

plt.figure(figsize=(8,5))
df["length"].plot(kind="hist", bins=20, color="salmon", edgecolor="black")
plt.title("Password Length Distribution")
plt.xlabel("Length")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("length_distribution.png")
plt.close()

strength = {"Weak": len(weak), "Strong": len(df) - len(weak)}
plt.figure(figsize=(5,5))
plt.pie(strength.values(), labels=strength.keys(), autopct="%1.1f%%", startangle=140, colors=["red","green"])
plt.title("Weak vs Strong Passwords")
plt.savefig("password_strength_pie.png")
plt.close()
