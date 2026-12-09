## Question 1

```bash
ls -I "chapters_all.txt" -I "*frontmatter*" -I "*backmatter*"
```

## Output 1
```bash
chapter01.txt  chapter04.txt  chapter07.txt  chapter10.txt
chapter02.txt  chapter05.txt  chapter08.txt  chapter11.txt
chapter03.txt  chapter06.txt  chapter09.txt  chapter12.txt

```


## Question 2

```bash
grep -nw Dinah --exclude="*frontmatter*" --exclude="*backmatter*" *
```

## Output 2
```bash
chapter01.txt:75:talking again. ‘Dinah’ll miss me very much to-night, I should think!’
chapter01.txt:76:(Dinah was the cat.) ‘I hope they’ll remember her saucer of milk at
chapter01.txt:77:tea-time. Dinah my dear! I wish you were down here with me! There are no
chapter01.txt:85:Dinah, and saying to her very earnestly, ‘Now, Dinah, tell me the truth:
chapter02.txt:160:about it. And yet I wish I could show you our cat Dinah: I think you’d
chapter03.txt:215:‘I wish I had our Dinah here, I know I do!’ said Alice aloud, addressing
chapter03.txt:218:‘And who is Dinah, if I might venture to ask the question?’ said the
chapter03.txt:222:‘Dinah’s our cat. And she’s such a capital one for catching mice you
chapter03.txt:233:‘I wish I hadn’t mentioned Dinah!’ she said to herself in a melancholy
chapter03.txt:235:cat in the world! Oh, my dear Dinah! I wonder if I shall ever see you
chapter04.txt:31:a rabbit! I suppose Dinah’ll be sending me on messages next!’ And she
chapter04.txt:35:think,’ Alice went on, ‘that they’d let Dinah stop in the house if it
chapter04.txt:174:out as loud as she could, ‘If you do. I’ll set Dinah at you!’
chapters_all.txt:75:talking again. ‘Dinah’ll miss me very much to-night, I should think!’
chapters_all.txt:76:(Dinah was the cat.) ‘I hope they’ll remember her saucer of milk at
chapters_all.txt:77:tea-time. Dinah my dear! I wish you were down here with me! There are no
chapters_all.txt:85:Dinah, and saying to her very earnestly, ‘Now, Dinah, tell me the truth:
chapters_all.txt:372:about it. And yet I wish I could show you our cat Dinah: I think you’d
chapters_all.txt:628:‘I wish I had our Dinah here, I know I do!’ said Alice aloud, addressing
chapters_all.txt:631:‘And who is Dinah, if I might venture to ask the question?’ said the
chapters_all.txt:635:‘Dinah’s our cat. And she’s such a capital one for catching mice you
chapters_all.txt:646:‘I wish I hadn’t mentioned Dinah!’ she said to herself in a melancholy
chapters_all.txt:648:cat in the world! Oh, my dear Dinah! I wonder if I shall ever see you
chapters_all.txt:688:a rabbit! I suppose Dinah’ll be sending me on messages next!’ And she
chapters_all.txt:692:think,’ Alice went on, ‘that they’d let Dinah stop in the house if it
chapters_all.txt:831:out as loud as she could, ‘If you do. I’ll set Dinah at you!’

```
## Question 3

```bash
grep -nwc Alice --exclude="*frontmatter*" --exclude="*backmatter*" --exclude="chapters_all.txt" *
```
## Output 3

```bash
chapter01.txt:28
chapter02.txt:24
chapter03.txt:23
chapter04.txt:31
chapter05.txt:35
chapter06.txt:43
chapter07.txt:51
chapter08.txt:38
chapter09.txt:51
chapter10.txt:30
chapter11.txt:16
chapter12.txt:23
```

## Question 4

The answer for question 4 is submitted as a separate bash script.

## Question 5
The answer for question 5 is submitted as a separate python script.

## Question 6 (this is the command to get the list of types with token counts)
```bash
tr ' ' '\n' <tokenized.txt | sort | uniq -c
```

## Question 6 (this is the command shows the first 5 outputs)
```bash
tr ' ' '\n' <tokenized.txt | sort | uniq -c | head -n5
```

## Output 6

```bash
 1 a-piece
      1 abide
      1 able
      1 absence
      1 acceptance
      1 accidentally
      1 account
      1 accounting
      1 accounts
      1 accusation
```
```bash
    450 !
     51 (
     56 )
     60 *
   2418 ,

```

## Question 6 (this is the command to sort the frequency is descending order.)
```bash
tr ' ' '\n' <tokenized.txt | sort | uniq -c | sort -nr
```

## Question 6 (command for getting the first 10 part of the output)
```bash
tr ' ' '\n' <tokenized.txt | sort | uniq -c | sort -nr | head -n10
```

## Output 6 (for getting the frequencies)
```bash
   2418 ,
   1638 the
   1115 ‘
   1112 ’
    989 .
    866 and
    725 to
    631 a
    595 it
    553 she
```

## Question 7
The first part of the command with tr replaces the space with new line so it will put each token at a new line from the tokenized file then it sorts the tokens and then gets the unique counts of each token so how many times each token has been repeated and print the count for that token once and then using the sort with -nr flag, the -n sorts the results numerically and the -r sorts them in the reverse order so that we can see an output as like it is shown in the snapshot.

## Question 8
```bash
tr ' ' '\n' <tokenized.txt | sort | uniq -c | sed -e 's/^ *//'
```

## Output 8 (for head -n 5)
```bash
450 !
51 (
56 )
60 *
2418 ,
```

## Question 8 (extract the first column)
```bash
tr ' ' '\n' <tokenized.txt | sort | uniq -c | sed -e 's/^ *//' | cut -d ' ' -f 1
```

## Question 8 (create sorted list of frequencies of frequencies)
```bash
tr ' ' '\n' <tokenized.txt | sort | uniq -c | sed -e 's/^ *//' | cut -d ' ' -f 1 | sort -n | uniq -c | sort -nr
```

## Question 9 
```bash
tr ' ' '\n' <tokenized.txt | sort | uniq -c | sed -e 's/^ *//' | cut -d ' ' -f 1 | sort -n | uniq -c | sort -nr | sed -e 's/^ *//'
```

## Question 10
```bash
tr ' ' '\n' <tokenized.txt > one_token_per_line
head -n5 one_token_per_line

chapter
i
.
down
the

```

```bash
tail -n+2 one_token_per_line >one_token_per_line_shifted
head -n5 one_token_per_line_shifted

i
.
down
the
rabbit-hole
```

```bash
paste one_token_per_line one_token_per_line_shifted | head -n5

chapter i
i       .
.       down
down    the
the     rabbit-hole

```

### Top most frequent bigrams in the material:

```bash
paste one_token_per_line one_token_per_line_shifted | sort | uniq -c | sort -nr | head -n 20


    460 ,       and
    427 .       ‘
    397 ,       ’
    330 ’       said
    282 !       ’
    241 ’       ‘
    207 said    the
    199 ,       ‘
    188 .       ’
    169 ‘       i
    157 ?       ’
    129 of      the
    115 said    alice
    108 ’       the
     97 in      a
     83 ,       i
     82 and     the
     79 it      was
     78 in      the
     78 alice   ,

```

## Question 11
```bash
paste one_token_per_line <(tail -n+2 one_token_per_line) <(tail -n+3 one_token_per_line) | sort | uniq -c | sort -nr

    216 ,       ’       said
    203 ’       said    the
    115 ’       said    alice
    110 .       ’       ‘
     69 .       ‘       i
     65 !       ’       said
     59 ,       ’       the
     54 *       *       *
     53 the     mock    turtle
     50 alice   .       ‘

```
## Question 12

```bash
paste one_token_per_line <(tail -n+2 one_token_per_line) <(tail -n+3 one_token_per_line) | sort | uniq -c | sort -nr | egrep -v '[[:punct:]]'

     53 the     mock    turtle
     30 the     march   hare
     29 said    the     king
     21 the     white   rabbit
     20 said    the     hatter
     19 said    to      herself
     19 said    the     mock
     18 said    the     caterpillar
     17 she     went    on
```
## Question 13 (10 most frequent after removing the punctuations)
  ```bash
     53 the     mock    turtle
     30 the     march   hare
     29 said    the     king
     21 the     white   rabbit
     20 said    the     hatter
     19 said    to      herself
     19 said    the     mock
     18 said    the     caterpillar
     17 she     went    on

```

## Question 14
```bash


```

