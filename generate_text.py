text = '''Hello there! Have you finished your text analysis program yet? Today is a wonderful day for coding. 
Please, check the string processing function carefully. ;---(((( Did you see this: :[[[ ? 
Do not forget to save your results to a file! This is extremely important. ;))))
How many words are in this specific sentence? :--------)] 
No, the previous example above is not a smiley because the brackets are different. 
But this one is a valid one: :-----------[[[[[. 
Work hard on your project to achieve greatness! :-('''

with open('text.txt', 'w', encoding="utf-8") as f:
    f.write(text)