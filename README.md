# Terminal Sudoku Game
## Opis projektu
Interaktywna gra Sudoku działająca w całości w terminalu, napisana w języku Python. Projekt pozwala na rozgrywkę w dwóch trybach (klasycznym 9x9 oraz mini 4x4) z dynamicznym interfejsem użytkownika.

## Główne funkcje
Dwa tryby gry: Mini-Sudoku (4x4) dla szybkiej rozgrywki oraz standardowe Sudoku (9x9).

Trzy poziomy trudności: Łatwy, Średni oraz Trudny (generowane dynamicznie).

Inteligentny system podpowiedzi: Funkcja pomocnika sugerująca możliwe liczby dla danego pola.

Wbudowany Solver: Algorytm potrafiący automatycznie rozwiązać planszę w dowolnym momencie gry.

Interfejs CLI: Obsługa kolorów i nawigacja klawiszami WASD dzięki bibliotece blessed.

## Technologie

Interfejs: blessed (obsługa terminala i zdarzeń klawiatury).

Testy: pytest (pełne pokrycie testami jednostkowymi logiki gry oraz operacji na planszy).
