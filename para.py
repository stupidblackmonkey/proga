import docx
from operator import itemgetter

doc = docx.Document('lion.docx')
counts = {}

for i in doc.paragraphs:
    # Разбиваем каждый абзац на слова
    words = i.text.split()
    
    for ii in words:
        # Считаем через get
        counts[ii] = counts.get(ii, 0) + 1



newcounts = dict(sorted(counts.items(), key = lambda item: item[1]))
# 2. Превращаем обратно в словарь


with open('slova.txt' , 'w', encoding='utf-8') as fak:
    for word, count in newcounts.items():
        if count > 3:
            fak.write(f"{word}: {count}\n")