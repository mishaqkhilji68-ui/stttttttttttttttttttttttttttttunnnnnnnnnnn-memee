class reverse:
    def __init__(self,word_rev):
        self.rev=word_rev
    def reverse_word(self):
        return self.rev[::-1]
gcccc=input("enter the word you want to reverse")
rev_ob=reverse(gcccc)
result= rev_ob.reverse_word()
print("reverse string:",result)