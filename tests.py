import pytest
from hangman_game import generate_word, generate_phrase, display_hidden, reveal_letters, is_wrong_guess

def test_generate_word():
    word = generate_word()
    assert word in ['apple', 'banana', 'cherry', 'date', 'elder', 'fig', 'grape']
    assert len(word) >= 3

def test_generate_phrase():
    phrase = generate_phrase()
    assert phrase in ['hello world', 'good day', 'nice weather', 'happy birthday', 'see you']
    assert ' ' in phrase

def test_display_hidden_word():
    assert display_hidden('apple', set()) == '_ _ _ _ _'

def test_display_hidden_phrase():
    assert display_hidden('hello world', set()) == '_ _ _ _ _   _ _ _ _ _'

def test_reveal_letters_correct():
    hidden = '_ _ _ _ _'
    guessed = set()
    new_hidden = reveal_letters('apple', hidden, 'p', guessed)
    assert new_hidden == '_ p p _ _'

def test_is_wrong_guess_true():
    assert is_wrong_guess('apple', 'z') == True

def test_is_wrong_guess_false():
    assert is_wrong_guess('apple', 'a') == False