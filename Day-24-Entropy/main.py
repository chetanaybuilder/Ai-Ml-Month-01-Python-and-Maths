import numpy as np

# 1. Taking two English text inputs
Text_A = input("Enter your first text: ")
Text_B = input("Enter your second text: ")

# 2. Converting text into lowercase and keeping only a-z
Text_A = ''.join(char for char in Text_A.lower() if 'a' <= char <= 'z')
Text_B = ''.join(char for char in Text_B.lower() if 'a' <= char <= 'z')

# 3. Creating dictionaries to count character frequencies
dict_A = {}
dict_B = {}

for char in Text_A:
    dict_A[char] = dict_A.get(char, 0) + 1

for char in Text_B:
    dict_B[char] = dict_B.get(char, 0) + 1

# 4. Creating one shared vocabulary
unique_chars = set(dict_A.keys()) | set(dict_B.keys())
characters = sorted(unique_chars)

# 5. Creating NumPy frequency arrays
count_A = np.array([dict_A.get(char, 0) for char in characters])
count_B = np.array([dict_B.get(char, 0) for char in characters])

# 6. Checking that both texts contain characters
if len(Text_A) == 0 or len(Text_B) == 0:
    raise ValueError("Both texts must contain at least one English letter.")

# 7. Converting frequencies into probabilities
P = count_A / np.sum(count_A)
Q = count_B / np.sum(count_B)

# 8. Calculating entropy
Entropy_A = -np.sum(P[P > 0] * np.log2(P[P > 0]))
Entropy_B = -np.sum(Q[Q > 0] * np.log2(Q[Q > 0]))

# 9. Additive smoothing for KL divergence
alpha = 0.01
K = len(characters)

P_smooth = (count_A + alpha) / (np.sum(count_A) + alpha * K)
Q_smooth = (count_B + alpha) / (np.sum(count_B) + alpha * K)

# 10. Calculating KL divergence
KL_Divergence = np.sum(
    P_smooth * np.log2(P_smooth / Q_smooth)
)

# 11. Printing results
print("\n===== ENGLISH CHARACTER ANALYZER =====")
print("Shared characters:", characters)
print("Entropy A:", Entropy_A, "bits")
print("Entropy B:", Entropy_B, "bits")
print("KL Divergence:", KL_Divergence, "bits")