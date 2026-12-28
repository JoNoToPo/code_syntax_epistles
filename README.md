# code_syntax_epistles
The Epistles reformatted in a Python like way based on Paul's nested thoughts

# How to use:
There are two ways to read these files. Both keep the parents of the line you are on pinned to the top of the screen.

## The reader page
1. go to https://jonotopo.github.io/code_syntax_epistles/
2. choose Ephesians or Galatians, or click "Open your own file" (it stays on your computer)
3. scroll to read, and click any pinned line to jump back to it
4. to find a verse, type it in "Go to verse" (eg. 4:17) and press enter

Every parent line is pinned as long as it fits on the screen. If some don't fit, make the text smaller.
If the file has verse references, they are shown in a column on the left,
once where each verse starts and on every pinned line.
In Chrome and Edge the page updates when you save your own file in another editor.
In other browsers, open the file again to see your changes.
You can also open reader.html straight from this folder, but then only your own files are listed.

## VScode's sticky scrolling feature
To enable scrolling for more than 4 lines:
    1. go to settings by pressing "ctrl" and "," at the same time
    2. type "Sticky Scroll: Max Line Count"
    3. replace the current number with 20

VScode also limits sticky lines to a quarter of the editor's height, so you may see fewer than 20.
A taller window or smaller text will show more.

Either way, this will allow you at any point in the epistles to see Paul's thought process and what he is directly referencing when he says anything like "therefore" or "for". You will also be able to read a summary of his chain of thought so far by reading from the first line in the sticky scroller a the top of the page down to your current line.

# Style Guide
We will use this sentence as our example sentence:
eg.
This is pair of two really long sentences that could, in theory, be split into multiple lines. These sentences should have all of the information needed to understand the style guide instructions.

1. A line should never be longer than the screen.
eg.
This is pair of two really long sentences that could, in theory, be split into multiple lines. 
These sentences should have all of the information needed to understand the style guide instructions.

2. New lines are created for legibility based on logical thoughts and punctuation.
eg. 
This is pair of two really long sentences that could,
in theory, 
be split into multiple lines.
These sentences should have all of the information needed 
to understand the style guide instructions.

3. Lines are indented into "buckets" based on what previous line most logically makes sense for it to be categorized under.
In the case that a line could both be referring to two different lines priority is given to the least indented line.
eg.
This is pair of two really long sentences that could,
    in theory, 
    be split into multiple lines. 
    These sentences should have all of the information needed 
        to understand the style guide instructions.

4. For an aside create a new line at the comma and double indent it.
An aside is a section of a sentence that could make sense if it was deleted.
Usually an aside has a comma that comes before and a comma that comes after. 
Usually an aside is explaining something that came in the portion of the sentence that came before the aside.
eg.
This is pair of two really long sentences that could
        , in theory, 
    be split into multiple lines. 
    These sentences should have all of the information needed 
        to understand the style guide instructions.

5. The key words of the argument should be [bracketed] with [square brackets].
Most lines should not have any brackets, because if every line is emphasized then nothing stands out.
The short example below has more brackets than a real passage should.
eg.
This is pair of [two really long sentences] that could
        , in theory, 
    be split into [multiple lines]. 
    These sentences should have all of [the information needed] 
        to understand [the style guide instructions].

6. Lines should be reordered to be readable at any point by simply reading from the 0th indent to the current line. 
eg.
This is pair of [two really long sentences] 
    that could
            , in theory, 
        be split into [multiple lines]. 
    These sentences should have all of [the information needed] 
        to understand [the style guide instructions].

The lines above now grammatically flow no matter how you read them (counting the first line of the example as line 1): 
if you read right through lines 1-6
or lines 1, 2, 3, 4 
or lines 1, 2, 4 
or lines 1, 5, 6

7. Lists start with numbers, go to letters then roman numerals.
Lists should still follow style guide 6 and make grammatical sense if read in other orders.
When the text comes back to an earlier item, reuse its label with .5, then .6, .7 and so on (2, 2.5, 2.6 or a, a.5, a.6).
eg. 
Category:
    1. thing 1
        explaination or continuation of thing 1
    2. thing 2
        a. first listed thing under thing 2
            I. first listed thing under thing 2.a
                explaination of 2.a.I
                    elaboration
            II. second listed thing under thing 2.a
            III. third listed thing under thing 2.a
        b. second listed thing under thing 2
    2.5 something under "category" but clearly referencing thing 2
        a. first listed thing under thing 2.5
        b. second listed thing under thing 2.5
            explaination or continuation of 2.5.b
        c. third listed thing under thing 2
    3. ...
        a. ...

8. If you have any notes or want to save indentation space or want to add a word to make it more legible, use ((double parentheses))
This is pair of [two really long sentences] 
    that could
            , in theory, 
        be split into [multiple lines]. 
    These sentences should have all of [the information needed] 
        to understand [the style guide instructions]. ((This is a note!))

9. If a line connects to more than one place, indent it under its main connection and note the others with ((ties back to ...)).
Indentation can only give a line one parent, but Paul's thoughts often have several.
Use verse references instead of line numbers, since line numbers change whenever the file is edited.
If the connection points forward, use ((picked back up in ...)) on the earlier line.
eg. (from Ephesians 3)
For this reason [I, Paul, a prisoner of Christ Jesus] on behalf of you Gentiles— ((picked back up in 3:14))
    ...
For this reason I bow my knees before [the Father] ((ties back to 3:1: picks up the sentence Paul broke off there))

10. End every line with its chapter and verse in {curly brackets}.
The reference goes at the end because sticky scrolling uses the spaces at the start of a line.
If a line covers more than one verse, give the range.
Skip the reference when reading a line aloud or checking that it makes grammatical sense.
eg. (from Ephesians 1)
even as [he chose us in him] before [the foundation of the world] {1:4}
        , that we should be [holy and blameless] before [him]. {1:4}
    1. In love he [predestined us] {1:4-5}

((That's the last style guideline!))
