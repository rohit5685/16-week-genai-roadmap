chunks = [
    {"source": "disk.md", "score": 0.91, "text": "Check usage with df -h"},
    {"source": "logs.md", "score": 0.42, "text": "Rotate logs weekly"},
    {"source": "disk.md", "score": 0.77, "text": "Find large files with du"},
    {"source": "net.md", "score": 0.30, "text": "Check DNS settings"},
]
def checking_source(chunk_results):
    res=[i["source"] for i in chunk_results]
    return res
   
def text_of_scores_greater_than_given_value(num,chunk_results):
    res=[i["text"] for i in chunk_results if i["score"]>=num]
    # for i in chunk_results:
    #     if i["score"]>=num:
    #         txt.append(i["text"])
    return res
def source_of_greater_than_given_value(num,chunk_results):
    src={i["source"] for i in chunk_results if i["score"]>=num}
    return src

print (checking_source(chunks))
print(text_of_scores_greater_than_given_value(0.5, chunks))
print(source_of_greater_than_given_value(0.5, chunks))