# The file should be put in the chapters folders to run.
import sys

for input_line in sys.stdin:
    # split by space
    splitted_line = input_line.split()
    first_part_of_line = splitted_line[0]
    second_part_of_line = splitted_line[1]
    chapter_name, count_of_Alice_word_occurances = first_part_of_line.split(':')
    count_of_lines = second_part_of_line
    proportion_result = int(count_of_Alice_word_occurances) / int(count_of_lines)
    
    print (f"The proportion of the lines with Alice word in them for chapter {chapter_name} is : {proportion_result}")
    
    
    
