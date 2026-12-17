list_id = []


with open('input1', 'r') as f:
    for line in f:
        line = line.strip()
        line = int(line)
        list_id.append(line)

print(list_id)

unique_id = []
for id in list_id:
    if id not in unique_id:
        unique_id.append(id)
print(sorted(unique_id))


counts = []
for id in unique_id:    
    counts.append(list_id.count(id))
print(counts)

sorted(counts)
print(sorted(counts))

sorted(counts)[-3:]
print(sorted(counts)[-3:])

idxs = []
idx = 0
for count in counts:
    if count in sorted(counts)[-3:]:
        idxs.append(idx)
    idx = idx + 1
print(idxs)


print(unique_id[idxs[0]]*unique_id[idxs[1]]*unique_id[idxs[2]])
