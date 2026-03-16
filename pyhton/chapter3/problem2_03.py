# Q = Write a program to fill in a latter template given below with name and date.

letter = '''Dear <|Name|>
            You are selected
            <|Date|>'''
print(letter.replace("<|Name|>","Varun").replace("<|Date|>","20 Aug 2054"))