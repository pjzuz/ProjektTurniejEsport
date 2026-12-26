# Dokumentacja kodu – System Zarządzania Turniejem E-sportowym

Dokumentacja wygenerowana na podstawie docstringów publicznych klas, metod i funkcji.

## Spis modułów

- [`models`](#moduł-models)
- [`roster`](#moduł-roster)
- [`tournament`](#moduł-tournament)
- [`formats`](#moduł-formats)
- [`formats.base`](#moduł-formatsbase)
- [`formats.SingleEliminationFormat`](#moduł-formatssingleeliminationformat)
- [`formats.DoubleEliminationFormat`](#moduł-formatsdoubleeliminationformat)
- [`formats.PointLeagueFormat`](#moduł-formatspointleagueformat)

---

## Moduł `models`

Modele domenowe opisujące turniej, drużyny, mecze oraz harmonogram rozgrywek.

### Klasa `Game`

Reprezentuje grę komputerową obsługiwaną przez turniej.

**Attributes:**
- `id` – Unikalny identyfikator gry.
- `name` – Nazwa gry.

### Klasa `Match`

Reprezentuje pojedynczy mecz pomiędzy dwiema drużynami.

**Attributes:**
- `id` – Unikalny identyfikator meczu w harmonogramie.
- `stage` – Etap turnieju, w którym odbywa się mecz.
- `round` – Numer rundy w ramach danego etapu.
- `TeamA` – Pierwsza drużyna (lub None, jeśli nie została jeszcze wyłoniona).
- `TeamB` – Druga drużyna (lub None, jeśli nie została jeszcze wyłoniona).
- `winner` – Zwycięska drużyna po zakończeniu meczu albo None.

#### Metody publiczne

##### `getLoser(self) -> models.Team | None`

Zwraca przegraną drużynę albo None, jeśli wynik meczu nie został jeszcze ustalony.

### Klasa `Schedule`

Harmonogram przechowujący listę meczów w turnieju.

**Attributes:**
- `matches` – Lista meczów wchodzących w skład harmonogramu.

#### Metody publiczne

##### `getMatch(self, matchId: int) -> models.Match`

Zwraca mecz o podanym identyfikatorze.

**Args:**
- `matchId` – Identyfikator szukanego meczu.

**Returns:**
- Obiekt Match odpowiadający podanemu identyfikatorowi.

**Raises:**
- `ValueError` – Jeśli w harmonogramie nie istnieje mecz o podanym identyfikatorze.

##### `getMatches(self) -> List[models.Match]`

Zwraca kopię listy wszystkich meczów w harmonogramie.

### Klasa `Stage(Enum)`

Etap rozgrywek turniejowych przypisany do meczu.

**Wartości:** `mainBracket` = `'mainBracket'`, `upperBracket` = `'upperBracket'`, `lowerBracket` = `'lowerBracket'`, `grandFinal` = `'grandFinal'`, `finalBracket` = `'finalBracket'`, `league` = `'league'`

### Klasa `Team`

Reprezentuje drużynę biorącą udział w turnieju.

**Attributes:**
- `id` – Unikalny identyfikator drużyny.
- `name` – Nazwa drużyny.

---

## Moduł `roster`

Moduł zarządzania zawodnikami oraz składami drużyn.

### Klasa `Player`

Zawodnik turnieju.

**Attributes:**
- `id` – Unikalny identyfikator zawodnika.
- `nick` – Pseudonim zawodnika.

### Klasa `Roster`

Skład drużyny w danej grze.

**Attributes:**
- `team` – Drużyna, do której należy skład.
- `game` – Gra, której dotyczy skład.
- `players` – Lista aktywnych zawodników w składzie.
- `invited` – Lista zawodników zaproszonych do składu.

### Funkcja `acceptInvitation(player: roster.Player, roster: roster.Roster, allRosters: List[roster.Roster]) -> None`

Przenosi zaproszonego zawodnika do aktywnego składu drużyny.

**Args:**
- `player` – Zawodnik akceptujący zaproszenie.
- `roster` – Docelowy skład, do którego zawodnik został zaproszony.
- `allRosters` – Lista wszystkich istniejących składów sprawdzana pod kątem aktywności zawodnika w innej drużynie.

**Raises:**
- `ValueError` – Jeśli zawodnik nie ma zaproszenia do wskazanego składu lub jest już aktywny w innym składzie.

---

## Moduł `tournament`

Moduł zawierający klasę zarządzającą przebiegiem turnieju.

### Klasa `Tournament`

Zarządza konfiguracją, przebiegiem, wynikami i wyłanianiem zwycięzcy turnieju.

#### Metody publiczne

##### `__init__(self, id: int, game: models.Game, teamLimit: int, format: formats.base.TournamentFormat) -> None`

Inicjalizuje nowy turniej.

**Args:**
- `id` – Unikalny identyfikator turnieju.
- `game` – Gra, w której odbywa się turniej.
- `teamLimit` – Maksymalna dopuszczalna liczba drużyn (co najmniej 2).
- `format` – Format rozgrywek określający sposób tworzenia harmonogramu i rozliczania wyników.

**Raises:**
- `ValueError` – Jeśli limit drużyn jest mniejszy niż 2.

##### `setFormat(self, f: formats.base.TournamentFormat) -> None`

Ustawia nowy format rozgrywek przed rozpoczęciem turnieju.

**Args:**
- `f` – Nowa strategia formatu turnieju.

**Raises:**
- `ValueError` – Jeśli turniej został już rozpoczęty.

##### `start(self, teams: List[models.Team]) -> None`

Rozpoczyna turniej z podaną listą drużyn i generuje harmonogram.

**Args:**
- `teams` – Lista unikalnych drużyn zgłoszonych do turnieju.

**Raises:**
- `ValueError` – Jeśli turniej już się rozpoczął, zgłoszono mniej niż 2 drużyny, przekroczono limit drużyn lub drużyna powtarza się na liście.

##### `enterResult(self, matchId: int, winner: models.Team) -> None`

Wprowadza wynik wskazanego meczu do aktywnego turnieju.

**Args:**
- `matchId` – Identyfikator zakończonego meczu.
- `winner` – Drużyna, która wygrała mecz.

**Raises:**
- `ValueError` – Jeśli turniej nie został jeszcze rozpoczęty, jest już zakończony lub wynik meczu jest nieprawidłowy.

##### `getWinner(self) -> models.Team | None`

Zwraca zwycięzcę turnieju albo None, jeśli turniej jeszcze trwa lub się nie rozpoczął.

##### `getSchedule(self) -> models.Schedule | None`

Zwraca harmonogram turnieju albo None, jeśli turniej nie został jeszcze rozpoczęty.

---

## Moduł `formats`

Pakiet zawierający implementacje obsługiwanych formatów rozgrywek turniejowych.

*Pakiet nie definiuje bezpośrednio klas ani funkcji publicznych.*

---

## Moduł `formats.base`

Abstrakcyjny interfejs dla formatów rozgrywek turniejowych.

### Klasa `TournamentFormat(ABC)`

Klasa bazowa definiująca kontrakt formatu rozgrywek w turnieju.

#### Metody publiczne

##### `generateSchedule(self, teams: List[models.Team]) -> models.Schedule`

Generuje harmonogram meczów na podstawie listy uczestniczących drużyn.

**Args:**
- `teams` – Lista drużyn biorących udział w turnieju.

**Returns:**
- Wygenerowany obiekt Schedule.

##### `applyResults(self, schedule: models.Schedule, matchId: int, winner: models.Team) -> None`

Rejestruje wynik meczu w harmonogramie i aktualizuje dalsze rundy.

**Args:**
- `schedule` – Harmonogram turnieju podlegający aktualizacji.
- `matchId` – Identyfikator rozegranego meczu.
- `winner` – Drużyna, która wygrała mecz.

##### `isFinished(self, schedule: models.Schedule) -> bool`

Sprawdza, czy turniej w danym formacie został zakończony.

**Args:**
- `schedule` – Harmonogram turnieju.

**Returns:**
- True, jeśli turniej dobiegł końca, w przeciwnym razie False.

##### `determineWinner(self, schedule: models.Schedule) -> models.Team | None`

Wyznacza zwycięzcę turnieju na podstawie harmonogramu.

**Args:**
- `schedule` – Harmonogram turnieju.

**Returns:**
- Zwycięska drużyna albo None, jeśli turniej nie jest jeszcze zakończony.

---

## Moduł `formats.SingleEliminationFormat`

Implementacja formatu pojedynczej eliminacji (single elimination).

### Klasa `SingleElimination(TournamentFormat)`

Format turniejowy pojedynczej eliminacji, w którym przegrana eliminuje drużynę.

#### Metody publiczne

##### `generateSchedule(self, teams: List[models.Team]) -> models.Schedule`

Generuje drabinkę pojedynczej eliminacji dla podanych drużyn.

**Args:**
- `teams` – Lista drużyn o liczebności będącej potęgą liczby 2 (co najmniej 2).

**Returns:**
- Harmonogram z wypełnioną pierwszą rundą i pustymi slotami na kolejne etapy.

**Raises:**
- `ValueError` – Jeśli liczba drużyn jest mniejsza niż 2 lub nie jest potęgą liczby 2.

##### `applyResults(self, schedule: models.Schedule, matchId: int, winner: models.Team) -> None`

Zapisuje zwycięzcę meczu i przenosi go do kolejnej rundy drabinki.

**Args:**
- `schedule` – Harmonogram turnieju.
- `matchId` – Identyfikator rozegranego meczu.
- `winner` – Zwycięska drużyna meczu.

**Raises:**
- `ValueError` – Jeśli mecz nie istnieje lub zwycięzca nie należy do drużyn meczu.

##### `isFinished(self, schedule: models.Schedule) -> bool`

Sprawdza, czy mecz finałowy w drabince ma już wyłonionego zwycięzcę.

##### `determineWinner(self, schedule: models.Schedule) -> models.Team | None`

Zwraca zwycięzcę meczu finałowego albo None, jeśli turniej jeszcze trwa.

---

## Moduł `formats.DoubleEliminationFormat`

Implementacja formatu podwójnej eliminacji (double elimination).

### Klasa `DoubleEliminationFormat(TournamentFormat)`

Format turniejowy podwójnej eliminacji z drabinką górną, dolną oraz wielkim finałem.

#### Metody publiczne

##### `generateSchedule(self, teams: List[models.Team]) -> models.Schedule`

Generuje pełny harmonogram podwójnej eliminacji.

Tworzy mecze górnej drabinki, dolnej drabinki oraz wielkiego finału.

**Args:**
- `teams` – Lista drużyn o liczebności będącej potęgą liczby 2 (minimum 4).

**Returns:**
- Wygenerowany harmonogram Schedule.

**Raises:**
- `ValueError` – Jeśli liczba drużyn jest mniejsza niż 4 lub nie jest potęgą liczby 2.

##### `applyResults(self, schedule: models.Schedule, matchId: int, winner: models.Team) -> None`

Zapisuje wynik meczu i przemieszcza zwycięzcę oraz przegranego w drabinkach.

**Args:**
- `schedule` – Harmonogram turnieju.
- `matchId` – Identyfikator rozegranego meczu.
- `winner` – Zwycięska drużyna meczu.

**Raises:**
- `ValueError` – Jeśli mecz nie istnieje, nie ma jeszcze przypisanych obu drużyn, wynik został już wprowadzony albo zwycięzca nie należy do drużyn uczestniczących w meczu.

##### `isFinished(self, schedule: models.Schedule) -> bool`

Sprawdza, czy wielki finał ma już ustalonego zwycięzcę.

##### `determineWinner(self, schedule: models.Schedule) -> models.Team | None`

Zwraca zwycięzcę wielkiego finału albo None, jeśli turniej jeszcze trwa.

---

## Moduł `formats.PointLeagueFormat`

Implementacja formatu ligi punktowej (każdy z każdym).

### Klasa `PointLeagueFormat(TournamentFormat)`

Format ligi punktowej, w której każda drużyna gra z każdą inną drużyną.

#### Metody publiczne

##### `__init__(self, points_per_win: int = 3) -> None`

Inicjalizuje format ligi punktowej.

**Args:**
- `points_per_win` – Liczba punktów przyznawana za zwycięstwo w meczu.

##### `generateSchedule(self, teams: List[models.Team]) -> models.Schedule`

Generuje harmonogram wszystkich unikalnych par drużyn w lidze.

**Args:**
- `teams` – Lista co najmniej 2 drużyn biorących udział w lidze.

**Returns:**
- Harmonogram zawierający wszystkie mecze ligowe.

**Raises:**
- `ValueError` – Jeśli liczba drużyn jest mniejsza niż 2.

##### `applyResults(self, schedule: models.Schedule, matchId: int, winner: models.Team) -> None`

Zapisuje zwycięzcę wskazanego meczu ligowego.

**Args:**
- `schedule` – Harmonogram turnieju.
- `matchId` – Identyfikator rozegranego meczu.
- `winner` – Zwycięska drużyna meczu.

**Raises:**
- `ValueError` – Jeśli mecz nie istnieje lub zwycięzca nie uczestniczył w meczu.

##### `isFinished(self, schedule: models.Schedule) -> bool`

Sprawdza, czy wszystkie mecze w lidze mają przypisanego zwycięzcę.

##### `determineWinner(self, schedule: models.Schedule) -> models.Team | None`

Zwraca drużynę z największą liczbą punktów albo None, jeśli liga trwa.
