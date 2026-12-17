

def hii(message:str)->str:
    return message

obj_hi=hii("hello")

print(f"This is a normal function returning this : {obj_hi}")

def sentence_refinement(func)->str:
    def actual_refinement(message:str)->str:
        x= 'This is actual refinement result cooking: ' + func(message) + "!"
        return x
    return actual_refinement

object_of_outer=sentence_refinement(hii)

print(object_of_outer("hello"))


@sentence_refinement
def bye(message:str)->str:
        return message
bye("byee")


