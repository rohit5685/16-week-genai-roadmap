#Tasks

#1. clean_question(text) returns the text trimmed and in lowercase." What is RAG? " → 'what is rag?'
def clean_question(txt):
  txt= txt.strip().lower()
  return txt


#2. is_valid(question) returns True only if it isn't empty after trimming and has at most 100 characters.

def is_valid(question):
  if(len(question.strip())>0 and len(question.strip())<=100):
    return True
  return False

# 3. parse_log(line) returns a tuple.
# "ERROR: port 80: refused" → ('ERROR', 'port 80: refused')

def parse_log(line):
  return tuple(i.strip() for i in line.split(":",1))

# 4. make_batches(items, size) uses range() and slicing.
# [1, 2, 3, 4, 5], 2 → [[1, 2], [3, 4], [5]]

# (AI apps often send documents for embedding in batches.)
def make_batches(items, size):
    chunks=[]
    for i in range(0,len(items),size): #0, 2
      batches=items[i:i+size]
      chunks.append(batches)
    return chunks

print(make_batches([1, 2, 3, 4, 5], 2))   # [[1, 2], [3, 4], [5]]
print(make_batches([1, 2, 3, 4], 2))      # [[1, 2], [3, 4]]
print(make_batches([1, 2], 5))            # [[1, 2]]
print(make_batches([], 3))                # []
def add_all(nums):
    total=0
    for n in nums:
        total = total + n
    return total

print(add_all([1, 2, 3]))





# 5. Run this, read the error, then fix it. It should print 6.


# print(clean_question("  What is RAG?  "))   # what is rag?
# print(is_valid("What is RAG?"))             # True
# print(is_valid("     "))                    # False
# print(is_valid("a" * 100))                  # True
# print(is_valid("a" * 101))                  # False
# print(parse_log("ERROR: port 80: refused"))
# print(parse_log("ERROR: port 80: refused"))   # ('ERROR', 'port 80: refused')
# print(parse_log("INFO:   service started  "))  # ('INFO', 'service started')