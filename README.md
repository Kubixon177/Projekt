Projekt zawiera własną implementację sześciu liniowych struktur danych opartych na węzłach (Node) oraz prostą aplikację okienkową w bibliotece Tkinter umożliwiającą ich interaktywne testowanie i wizualizację.

Zaimplementowane struktury:
1.Lista jednokierunkowa
2.Lista dwukierunkowa
3.Lista cykliczna jednokierunkowa
4.Lista cykliczna dwukierunkowa
5.Kolejka FIFO
6.Stos LIFO

Struktura projektu:
Projekt.py – definicje klasy `Node` oraz wszystkich sześciu struktur danych.
Aplikacja.py – aplikacja okienkowa GUI(Tkinter).
testy.py – zestaw testów konsolowych weryfikujących poprawność działania struktur.
README.md – dokumentacja projektu

Użycie narzędzi AI w projekcie:
Podczas realizacji projektu wykorzystano model językowy Gemini oraz Claude w zakresie:
Weryfikacja poprawności przepinania wskaźników (head, tail, next_node, previous_node) podczas usuwania i dodawania elementów z początku i końca w listach cyklicznych.
Pomoc w zaprojektowaniu warstwy wizualnej w pliku Aplikacja.py, w szczególności rysowania prostokątów węzłów, strzałek dwukierunkowych oraz łuków powrotnych na komponencie Canvas.
opracowanie struktury pliku README.md
