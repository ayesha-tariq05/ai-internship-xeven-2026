# Test Cases

## Program 1: Age Category Classifier

| Test Case | Input | Expected Output | Result |
|-----------|-------|-----------------|--------|
| Valid Child | Name: Ali, Age: 10 | Category: Child, Child message displayed | ✅ Pass |
| Valid Teenager | Name: Sara, Age: 15 | Category: Teenager, Teenager message displayed | ✅ Pass |
| Valid Adult | Name: Ahmed, Age: 30 | Category: Adult, Adult message displayed | ✅ Pass |
| Valid Senior | Name: Fatima, Age: 70 | Category: Senior, Senior message displayed | ✅ Pass |
| Negative Age | Age: -5 | Error: "Age cannot be negative." | ✅ Pass |
| Age Above Limit | Age: 150 | Error: "Enter realistic age." | ✅ Pass |
| Non-numeric Input | Age: abc | ValueError handled and error message displayed | ✅ Pass |
| Decimal Input | Age: 20.5 | ValueError handled and error message displayed | ✅ Pass |

## Program 2: Student Grade Calculator

| Test Case | Input | Expected Output | Result |
|-----------|-------|-----------------|--------|
| Grade A | Name: Ali, Marks: 95 | Grade A, "Excellent Work!" | ✅ Pass |
| Grade B | Name: Sara, Marks: 85 | Grade B, "Good Job!" | ✅ Pass |
| Grade C | Name: Ahmed, Marks: 75 | Grade C, "Performance could be better." | ✅ Pass |
| Grade D | Name: Fatima, Marks: 65 | Grade D, "Improvement required." | ✅ Pass |
| Grade F | Name: John, Marks: 45 | Grade F, "Poor performance! Failed." | ✅ Pass |
| Negative Marks | Marks: -10 | Error: "Marks cannot be negative." | ✅ Pass |
| Marks Above 100 | Marks: 120 | Error: "Out of range." | ✅ Pass |
| Non-numeric Input | Marks: abc | ValueError handled and error message displayed | ✅ Pass |
| Decimal Input | Marks: 89.5 | ValueError handled and error message displayed | ✅ Pass |
| Boundary Value | Marks: 90 | Grade A | ✅ Pass |
| Boundary Value | Marks: 80 | Grade B | ✅ Pass |
| Boundary Value | Marks: 70 | Grade C | ✅ Pass |
| Boundary Value | Marks: 60 | Grade D | ✅ Pass |
| Boundary Value | Marks: 59 | Grade F | ✅ Pass |