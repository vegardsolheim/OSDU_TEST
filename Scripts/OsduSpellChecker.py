import re
import os
# noinspection PyPackageRequirements
from spellchecker import SpellChecker  # this is weird but the package is called pyspellchecker in requirements.txt

from Scripts.Constants import Constants


class OsduSpellChecker(object):
    SYMBOLS = [',', '.', ';', '[', ']', '{', '}', '(', ')', '-', '_', '°', '&', '@', '#', '/', '|', '\\', '!', '+', '$',
               "'", '"', '=', '<', '>', '?', ':', '%', '*', '“', '”', '…', '–', '~', '^', '’', '‘', '`']
    GUID = '[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}'
    KNOWN_MISTAKES = {'DataRuleDimensionType': ['dimentsions'],
                      'ResourceLifecycleStatus': ['recieved'],
                      'LogCurveType': ['reciever', 'receiverd'],
                      'ImageLightingCondition': ['dpolarisation']  # part of a URL
                      }
    __NEW_WORDS = set()

    def __init__(self):
        self.guid_removal = re.compile(OsduSpellChecker.GUID)
        for i in range(10):
            self.SYMBOLS.append(str(i))
        self.context = ''
        self.spell = SpellChecker(language='en', case_sensitive=False)
        self.word_list = OsduSpellChecker.__NEW_WORDS
        self.curated_word_list = set()
        self.dictionary_path = os.path.join(Constants.SCHEMA_ROOT, *Constants.PROPOSALS_FOLDER, Constants.DICTIONARY)
        self.rx = '[' + re.escape(''.join(self.SYMBOLS)) + ']'
        if os.path.exists(self.dictionary_path):
            with open(self.dictionary_path, "r", encoding=Constants.UTF8) as text_file:
                temp = text_file.read().splitlines()
                self.word_list = set(temp)
                self.curated_word_list = sorted(list(self.word_list))
                self.spell.word_frequency.load_words(self.word_list)
            with open(self.dictionary_path, "w", encoding=Constants.UTF8) as text_file:
                text_file.write('\n'.join(self.curated_word_list))

    @staticmethod
    def reset():
        OsduSpellChecker.__NEW_WORDS = set()

    def check_text(self, text):
        errors = set()
        if isinstance(text, str):
            text = self.__remove_symbols(text)
            words = text.split()
            split_words = []
            for word in words:
                if len(word) > 1:  # ignore single letters
                    split_words.extend(OsduSpellChecker.__camel_case_split(word))
            errors = self.spell.unknown(split_words)
            errors = self.__filter_known_errors(errors)
            self.word_list.update(errors)
        return errors

    def __filter_known_errors(self, errors: set) -> set:
        if not errors:
            return errors
        for k, known_errors in self.KNOWN_MISTAKES.items():
            if k in self.context:
                for ke in known_errors:
                    if ke in errors:
                        errors.remove(ke)
        return errors

    def __remove_symbols(self, text):
        txt = re.sub(self.guid_removal, ' ', text)
        return re.sub(self.rx, ' ', txt)

    def export(self):
        new_words = {word for word in self.word_list if word not in self.curated_word_list}
        new_words = sorted(new_words)
        new_path = self.dictionary_path.replace(Constants.DICTIONARY_EXT, Constants.DICTIONARY_NEW_WORDS_EXT)
        OsduSpellChecker.__NEW_WORDS = set(new_words)
        with open(new_path, "w", encoding=Constants.UTF8) as text_file:
            text_file.write('\n'.join(new_words))

    @staticmethod
    def __camel_case_split(text):
        words = re.sub(r'((?<=[a-z])[A-Z]|(?<!\A)[A-Z](?=[a-z]))', r' \1', text)
        return words.split()
