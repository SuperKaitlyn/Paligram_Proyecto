import load_dictionary
import load_dictionary as ld


word_list = load_dictionary.load('2of4brif.txt')

loaded_txt = ld.load('2of4brif.txt')
pali_list = []

for word in loaded_txt:
    if word == word[:: -1]:
        pali_list.append(word)

print(*pali_list, sep='\n')
print(f"Number of Palindromes found: {len(pali_list)}")