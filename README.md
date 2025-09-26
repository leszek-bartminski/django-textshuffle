PL:

# Text Shuffle (Django)

Prosta aplikacja webowa napisana w Django, która umożliwia przesłanie pliku `.txt`, a następnie „przemieszanie” liter wewnątrz każdego słowa (przy czym pierwsza i ostatnia litera pozostają na swoim miejscu).

## Komentarze i nazewnictwo w kodzie
- Zgodnie z najlepszymi praktykami wszystkie nazwy w kodzie (zmienne, funkcje, klasy itp.) są zapisane w języku angielskim.  
- Dla spójności również komentarze w plikach źródłowych są po angielsku – krótkie, zwięzłe i opisowe, tak aby maksymalnie szybko oddawały logikę aplikacji i nie pozostawiały niejasności.  
- Plik `README.md` przygotowałem w dwóch wersjach językowych, jako miejsce na wszystkie istotne informacje i uwagi dotyczące działania aplikacji.


## Funkcjonalności
- Strona główna zawiera formularz do przesyłania pliku tekstowego.
- Po przesłaniu pliku użytkownik zostaje przekierowany na stronę z wynikiem, gdzie wyświetlany jest przetworzony tekst.
- Możliwość pobrania zmodyfikowanego tekstu jako pliku `.txt`.
- Prosta nawigacja między stronami:
  - po przesłaniu pliku -> przejście ze strony głównej do strony wynikowej,
  - na stronie wynikowej dostępny link "<- Wróć" umożliwia powrót na stronę główną.

## Uwagi nt. optymalizacji kodu
Aplikacja została stworzona z naciskiem na **prostotę** i **czytelność** kodu, zgodnie z zasadami:
- **KISS** (Keep It Simple, Stupid) – rozwiązanie jest maksymalnie proste, bez nadmiarowych elementów i komplikacji, przy jednoczesnym zachowaniu standardowej struktury Django.  
- **DRY** (Don't Repeat Yourself) – kod unika powtarzalności i jest łatwy do modyfikacji lub rozbudowy.

W projekcie nie ma pliku models.py, ponieważ aplikacja nie wymaga żadnego własnego modelu danych.
Przetworzony tekst jest przechowywany tylko tymczasowo w sesji użytkownika, a nie w bazie danych.

W Django models.py służy do definiowania struktur danych przechowywanych trwale w bazie (np. użytkownicy, posty, zamówienia).
W tym zadaniu nie jest to potrzebne, więc dodawanie pustego pliku models.py byłoby sztuczne i niezgodne z zasadą KISS.

Takie projekty — bez własnych modeli, działające tylko na widokach, formularzach i sesjach — są w pełni poprawne i zgodne z dobrymi praktykami Django.

## Wymagania

Projekt wymaga **Django 5.x**.  
Zależności są zdefiniowane w pliku `requirements.txt`.

Instalacja zależności:

```bash
pip install -r requirements.txt
```

## Uruchomienie serwera developerskiego:

python manage.py migrate
python manage.py runserver

------------------------------------------------------------------------------

ANG:

# Text Shuffle (Django)

A simple web application written in Django that allows uploading a `.txt` file and then "shuffling" the letters inside each word (with the first and last letter remaining in place).

## Comments and Naming Conventions
- Following best practices, all names in the code (variables, functions, classes, etc.) are written in English.  
- For consistency, source code comments are also in English – short, concise, and descriptive, to convey the application logic as quickly as possible without leaving any ambiguity.  
- The `README.md` file has been prepared in two language versions, serving as a place to include all important information and notes about the application.

## Features
- The homepage contains a form for uploading a text file.
- After uploading, the user is redirected to the result page where the processed text is displayed.
- The processed text can be downloaded as a `.txt` file.
- Simple navigation between pages:
  - after uploading -> transition from the homepage to the result page,
  - on the result page, a "<- Back" link allows returning to the homepage.

## Code Optimization Notes
The application has been created with a focus on **simplicity** and **readability**, following the principles:
- **KISS** (Keep It Simple, Stupid) – the solution is kept as simple as possible, without unnecessary elements or complexity, while still following Django’s standard project structure. 
- **DRY** (Don't Repeat Yourself) – the code avoids redundancy and is easy to modify or extend.

This project does not include a models.py file, because the application does not require any custom data model.
The processed text is stored only temporarily in the user session, not in the database.

In Django, models.py is used to define data structures that should be stored permanently in the database (e.g., users, posts, orders).
Here it is not necessary, so adding an empty models.py would be artificial and against the KISS principle.

Projects like this — without custom models, working only with views, forms, and sessions — are perfectly valid and follow Django best practices.

## Requirements

The project requires **Django 5.x**.  
Dependencies are defined in the `requirements.txt` file.

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the development server:

python manage.py migrate
python manage.py runserver