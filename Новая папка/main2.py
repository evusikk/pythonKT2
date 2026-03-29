from game_module import (
    symbol,
    answer,
    quantity_of_lives,
    hints,
    words,
    count,
    game,
    get_word,
    get_hint,
    get_table,
    get_lives,
    get_counter,
    alive,
    print_question,
    word_correct,
    print_victory,
    contains,
    open_letter,
    minus_live,
    plus_count,
    print_wrong,
    table_word,
    you_lose
)


while game(answer):
    word = get_word(words)
    hint = get_hint(word, hints)
    table = get_table(word, symbol)
    lives = get_lives(quantity_of_lives)
    counter_files = get_counter(count)

    while alive(lives):
        guess = print_question(table, lives, hint, counter_files)

        if word_correct(word, guess):
            answer = print_victory(word, table)
            break
        elif contains(word, guess):
            table = open_letter(word, guess, table)
        else:
            print_wrong(hint)
            lives = minus_live(lives)
            hint = get_hint(word, hints)
            counter_files = plus_count(counter_files)

        if table_word(word, table):
            answer = print_victory(word, table)
            break

    if not alive(lives):
        answer = you_lose(word)
