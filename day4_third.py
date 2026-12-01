chunks = [
    {"source": "disk.md", "score": 0.91, "text": "Check usage with df -h"},
    {"source": "logs.md", "score": 0.42, "text": "Rotate logs weekly"},
    {"source": "disk.md", "score": 0.77, "text": "Find large files with du"},
    {"source": "net.md", "score": 0.30, "text": "Check DNS settings"},
]



def count_sources(chunks):

    sources=[i["source"] for i in chunks ]
    sources_count={}
    for i in sources:
        sources_count[i]=sources_count.get(i,0)+1
    return sources_count


print(count_sources(chunks))