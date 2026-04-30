import re
import zipfile
import os

class Text:
    def __init__(self, filename):
        self.text = ''
        self.filename = filename
        self.__load_text()
        self.sentences = self.__sentences()
        self.narrative_sentences = self.__narrative_sentences()
        self.interrogative_sentences = self.__interrogative_sentences()
        self.incentive_sentences = self.__incentive_sentences()
        Text.__archive()
    def __load_text(self):
        with open(self.filename, 'r', encoding="utf-8") as f:
            try:
                self.text = f.read()
            except Exception:
                self.text = ''
    @staticmethod
    def __store_file(filename, lst):
        with open(filename, 'w', encoding="utf-8") as f:
            for item in lst:
                f.write(item + '\n')
    @staticmethod
    def __archive():
        files_to_zip = [
            'sentences.txt',
            'narrative_sentences.txt',
            'interrogative_sentences.txt',
            'incentive_sentences.txt',
        ]
        with zipfile.ZipFile('new_archive.zip', 'w') as archive:
            for filename in files_to_zip:
                archive.write(filename, arcname=os.path.basename(filename))
    @staticmethod
    def archive_files():
        files = []
        with zipfile.ZipFile('new_archive.zip', 'r') as archive:
            for filename in archive.namelist():
                files.append(filename)
        return files
    def __sentences(self):
        result = re.findall(r'\b[^.!?]+[.!?]', self.text)
        Text.__store_file(
            'sentences.txt',
            result
        )
        return [re.sub(r'\n', ' ', s) for s in result]
    def __narrative_sentences(self):
        result = re.findall(r'\b[^.?!]+\.', self.text)
        Text.__store_file(
            'narrative_sentences.txt',
            result
        )
        return [re.sub(r'\n', ' ', s) for s in result]
    def __interrogative_sentences(self):
        result = re.findall(r'\b[^.?!]+\?', self.text)
        Text.__store_file(
            'interrogative_sentences.txt',
            result
        )
        return [re.sub(r'\n', ' ', s) for s in result]
    def __incentive_sentences(self):
        result = re.findall(r'\b[^.?!]+!', self.text)
        Text.__store_file(
            'incentive_sentences.txt',
            result
        )
        return [re.sub(r'\n', ' ', s) for s in result]
    def sentences_count(self):
        return len(self.sentences)
    def narrative_sentences_count(self):
        return len(self.narrative_sentences)
    def interrogative_sentences_count(self):
        return len(self.interrogative_sentences)
    def incentive_sentences_count(self):
        return len(self.incentive_sentences)
    def mean_sentence_and_word_length(self):
        symbols_count = 0
        words_count = 0
        for sentence in self.sentences:
            words = re.findall(r'[a-zA-Z]+', sentence)
            words_count += len(words)
            for word in words:
                symbols_count += len(word)
        if self.sentences_count() == 0 or words_count == 0:
            return 0, 0
        mean_sent = symbols_count / self.sentences_count()
        mean_word = symbols_count / words_count
        return round(mean_sent, 2), round(mean_word, 2)
    def smiles_count(self):
        res = re.findall(r'[:;]-*(?:\(+|\)+|\[+|\]+)', self.text)
        return len(res)
    def word_g_o_interval(self):
        result = []
        for sentence in self.sentences:
            words = re.findall(r'[a-zA-Z]+', sentence)
            for word in words:
                if re.search(r'[g-o]', word):
                    result.append(word)
        return result
    @staticmethod
    def is_correct_email(email):
        pattern = r'^[a-zA-Z]\w*@[a-zA-Z]+(?:\.\w{1,3})?'
        return re.match(pattern, email) is not None
    @staticmethod
    def words_count(string):
        return len(re.findall(r'[a-zA-Z]+', string))

text = Text('text.txt')
# print(text.sentences_count())
# print(text.sentences, '\n')
# print(text.narrative_sentences_count())
# print(text.narrative_sentences, '\n')
# print(text.interrogative_sentences_count())
# print(text.interrogative_sentences, '\n')
# print(text.incentive_sentences_count())
# print(text.incentive_sentences, '\n')
# print(text.mean_sentence_and_word_length(), '\n')
# print(text.smiles_count())
# print(text.word_g_o_interval())
# print(Text.is_correct_email('Just Text2'))
# print(Text.words_count(text.text))
# for file in Text.archive_files():
#     print(file)
