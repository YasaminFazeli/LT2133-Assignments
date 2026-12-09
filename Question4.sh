#!/bin/bash

# the file should be put in the chapters folder to run
# Question 4 part 1
grep -wc Alice chapter* > Question4_part1_output.txt

# Question 4 part 2
wc -l  chapter* | grep  "\.txt$" > Question4_part2_output.txt

# Question 4 part 3
paste <(grep -wc Alice chapter*) <(wc -l  chapter* | grep  "\.txt$")

# Question 4 part 4
rm Question4_part1_output.txt Question4_part2_output.txt


