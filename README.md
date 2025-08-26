# reverse-words
Reverse words in a sentence.

🔹 Common Slicing Patterns
Expression	Meaning	Example (s="Sathwik")	Result
s[start:stop]	From start up to but not including stop	s[0:4]	"Sath"
s[start:]	From start to end	s[2:]	"thwik"
s[:stop]	From beginning up to but not including stop	s[:3]	"Sat"
s[:]	Whole string (copy)	s[:]	"Sathwik"
s[-n:]	Last n chars	s[-3:]	"wik"
s[:-n]	Everything except last n chars	s[:-2]	"Sathw"
s[::-1]	Reverse entire string	s[::-1]	"kiwhtaS"
s[::2]	Every 2nd char (step = 2 forward)	s[::2]	"Stwi"
s[1::2]	Every 2nd char starting at index 1	s[1::2]	"ahi"
s[::-2]	Every 2nd char backwards	s[::-2]	"khtS"
s[-1:-5:-1]	From last char, 4 chars backward	"kiwh"	"kiwh"


🔹 Key Takeaways

Negative index = count from right side.

s[-1] = "k" (last char).

s[-len(s)] = s[0] (first char).

Step (3rd argument) controls direction:

Positive step → left ➡ right

Negative step → right ➡ left (reversal possible ✅).

Stop is exclusive → slice never includes the stop index itself.


##################################################################################

1. How .append() works

In Python, list.append(x):

adds the item x to the end of the list

modifies the list in place

returns None (always)

2. Example
my_list = [1, 2, 3]

result = my_list.append(4)

print(my_list)   # [1, 2, 3, 4] ✅ list was updated
print(result)    # None ❌ append() does not return the list


So:

my_list is now [1, 2, 3, 4]

But if you assign result = my_list.append(4), result will become None.

✅ Rule of thumb

If a method modifies the list in place (like .append(), .sort(), .remove()), it usually returns None.

If you want the updated list, just use the same variable — don’t assign back.