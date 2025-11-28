# 读取并清理词汇
with open('wordlist.txt', 'r') as f:
    cleaned_words = [word.strip() for word in f 
                    if '-' not in word and '(' not in word and ')' not in word]

# 使用清理后的词汇列表
print(cleaned_words)