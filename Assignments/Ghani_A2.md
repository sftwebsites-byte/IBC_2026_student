# Assignment 2: R and HPC

## 1. Loaded Dice?

### A. Simulate sums of two fair dice

I simulate many rolls of two fair dice. Each die can land on any number from 1 to 6. I add the results and calculate the proportion of rolls that produce each possible sum, from 2 to 12.

```r
simulate_dice <- function(n = 100000) {
  die1 <- sample(1:6, size = n, replace = TRUE)
  die2 <- sample(1:6, size = n, replace = TRUE)

  sums <- die1 + die2

  data.frame(
    sum = 2:12,
    probability = as.numeric(
      prop.table(table(factor(sums, levels = 2:12)))
    )
  )
}

set.seed(1)
dice_distribution <- simulate_dice()
dice_distribution
```

`sample()` generates random die rolls, and `replace = TRUE` allows each roll to be independent. `table()` counts the sums, while `prop.table()` converts the counts to probabilities. I use `set.seed(1)` so the same simulated results can be reproduced.

### B. Probabilities of the three outcomes

I add the simulated probabilities for sums below 7, equal to 7, and above 7.

```r
p_less_than_7 <- sum(dice_distribution$probability[dice_distribution$sum < 7])
p_exactly_7 <- sum(dice_distribution$probability[dice_distribution$sum == 7])
p_more_than_7 <- sum(dice_distribution$probability[dice_distribution$sum > 7])

p_less_than_7
p_exactly_7
p_more_than_7
```

My simulation estimated the probabilities as 0.41533 for less than 7, 0.16549 for exactly 7, and 0.41918 for more than 7. The values are close to the fair-dice probabilities; the small differences are due to random sampling.

### C. Probability of the winning streak

I multiply the chance of three wins on bets below 7 by the chance of two wins on bets of exactly 7. I assume each roll is independent and the bets were chosen before the rolls.

```r
p_streak <- p_less_than_7^3 * p_exactly_7^2
p_streak
p_streak * 100
```

Using my simulation, the probability is about 0.001962, or 0.1962%. This is the chance of the described streak if the dice are fair.

## 2. Calculating final grades

I read the provided grade table directly from the course repository.

```r
grades <- read.csv("https://raw.githubusercontent.com/rmarquezp/IntroBiolComp-2026/main/Assignment2/2214_Grades_sim.csv")
```

### A. Function for one student

I define a function that calculates the average practical, assignment, and peer-grading scores for one student. I calculate the project grade from its four weighted components, then combine the categories using the course weights.

```r
calculate_final_grade <- function(student) {
  practical_columns <- paste0("Practical_", 1:11)

  practical_average <- mean(unlist(student[practical_columns]))
  assignment_average <- mean(c(student$Assignment_1, student$Assignment_2))
  peer_average <- mean(c(student$PeerGrading_A1, student$PeerGrading_A2))

  project_grade <-
    0.05 * student$Project_Topic +
    0.10 * student$Project_Proposal_Pres +
    0.425 * student$Project_Final_Report +
    0.425 * student$Project_Final_Pres

  0.40 * practical_average +
    0.15 * assignment_average +
    0.15 * peer_average +
    0.30 * project_grade
}

calculate_final_grade(grades[1, ])
```

For the first student, the function returns about 79.47477.

### B. Apply the function with a loop

I create a new column and use a loop to calculate each student's grade one row at a time.

```r
grades$Final_Grade <- NA

for (i in 1:nrow(grades)) {
  grades$Final_Grade[i] <- calculate_final_grade(grades[i, ])
}

head(grades)
```

The loop uses `i` to select each row. The function returns one grade, which I store in the matching row of `Final_Grade`.

### C. Apply the calculation with vectorization

I use `rowMeans()` to calculate each student's averages for whole columns at once. Then I calculate each project grade and combine the weighted scores.

```r
grades_vectorized <- grades

practical_average <- rowMeans(grades_vectorized[paste0("Practical_", 1:11)])
assignment_average <- rowMeans(grades_vectorized[c("Assignment_1", "Assignment_2")])
peer_average <- rowMeans(grades_vectorized[c("PeerGrading_A1", "PeerGrading_A2")])

project_grade <-
  0.05 * grades_vectorized$Project_Topic +
  0.10 * grades_vectorized$Project_Proposal_Pres +
  0.425 * grades_vectorized$Project_Final_Report +
  0.425 * grades_vectorized$Project_Final_Pres

grades_vectorized$Final_Grade <-
  0.40 * practical_average +
  0.15 * assignment_average +
  0.15 * peer_average +
  0.30 * project_grade

head(grades_vectorized)
```

To compare the methods, I repeat each calculation 1,000 times and use `system.time()` to measure the elapsed time.

```r
loop_time <- system.time({
  for (j in 1:1000) {
    for (i in 1:nrow(grades)) {
      calculate_final_grade(grades[i, ])
    }
  }
})

vector_time <- system.time({
  for (j in 1:1000) {
    practical_average <- rowMeans(grades[paste0("Practical_", 1:11)])
    assignment_average <- rowMeans(grades[c("Assignment_1", "Assignment_2")])
    peer_average <- rowMeans(grades[c("PeerGrading_A1", "PeerGrading_A2")])

    project_grade <-
      0.05 * grades$Project_Topic +
      0.10 * grades$Project_Proposal_Pres +
      0.425 * grades$Project_Final_Report +
      0.425 * grades$Project_Final_Pres

    final_grade <-
      0.40 * practical_average +
      0.15 * assignment_average +
      0.15 * peer_average +
      0.30 * project_grade
  }
})

loop_time
vector_time
```

In my run, the loop took about 1.31 seconds and the vectorized calculation about 0.09 seconds. The vectorized method was faster for this data. Timing can vary between runs and computers.

### D. Assign letter grades

I use an `if`/`else` function to map each final numerical grade to the letter-grade ranges in the assignment. `sapply()` applies that function to all students.

```r
letter_grade <- function(grade) {
  if (grade >= 93) {
    "A"
  } else if (grade >= 90) {
    "A-"
  } else if (grade >= 87) {
    "B+"
  } else if (grade >= 83) {
    "B"
  } else if (grade >= 80) {
    "B-"
  } else if (grade >= 77) {
    "C+"
  } else if (grade >= 73) {
    "C"
  } else if (grade >= 70) {
    "C-"
  } else if (grade >= 67) {
    "D+"
  } else if (grade >= 63) {
    "D"
  } else if (grade >= 60) {
    "D-"
  } else {
    "F"
  }
}

grades$Letter_Grade <- sapply(grades$Final_Grade, letter_grade)
head(grades)
```
3. Parallelise

A. Home directory

I then accessed Tinkercliffs and made a new home directory.

```bash

cd /scratch/marquezlab/BIOL2214/

mkdir Sahil_Ghani

cd Sahil_Ghani

cp ../download_clean_qc.sh ./

```

B. Edit script

Using nano I opened up my script.

```bash
