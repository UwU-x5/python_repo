# Dokumentace hry Snake

Tento projekt obsahuje jednoduchou verzi hry Snake napsanou v Pythonu pomocí knihovny Pygame. Hra se ovládá klávesnicí, zobrazuje skóre a po srážce umožňuje rychlý restart.

## Požadavky

- Python 3.10 nebo novější
- Nainstalovaná knihovna `pygame`

Knihovnu lze nainstalovat například příkazem:

```powershell
pip install pygame
```

## Spuštění

Ze složky souboru `snake.py` spusťte:

```powershell
python snake.py
```

Po spuštění se otevře okno o velikosti 720 × 480 pixelů plus 52pixelový horní stavový pruh.

## Ovládání

| Akce | Klávesy |
|---|---|
| Pohyb nahoru | šipka nahoru nebo `W` |
| Pohyb dolů | šipka dolů nebo `S` |
| Pohyb doleva | šipka doleva nebo `A` |
| Pohyb doprava | šipka doprava nebo `D` |
| Ukončení hry | `Esc` |
| Zavření okna | tlačítko zavření okna |
| Nová hra po Game Over | `Space` nebo `R` |

Had se nesmí otočit přímo o 180° proti svému současnému směru.

## Herní pravidla

- Hráč ovládá hlavu hada pohybující se po mřížce po 20 pixelových políčkách.
- Jídlo se zobrazuje jako růžový kruh.
- Po sebrání jídla se skóre zvýší o jeden bod, had se prodlouží a jídlo se přesune na náhodné volné políčko.
- Nejlepší dosažené skóre je drženo v proměnné `best_score` po dobu běhu programu.
- Srážka se stěnou nebo vlastním tělem ukončí aktuální běh a zobrazí obrazovku `GAME OVER`.
- Po Game Over lze okamžitě začít novou hru klávesami `Space` nebo `R`.

## Stavový pruh

Horní pruh zobrazuje:

- aktuální skóre;
- nejlepší skóre;
- aktuální RGB barvu hlavy;
- aktuální RGB barvu těla.

## Struktura programu

Celý program je uložen ve třídě `SnakeGame`.

### `SnakeGame.__init__()`

Inicializuje Pygame, názvy okna, obrazovku, časovač, písma a první stav hry.

### `SnakeGame.change_direction()`

Uloží požadovaný nový směr, pokud není opačný k aktuálnímu pohybu.

### `SnakeGame.get_input()`

Čte události Pygame, zpracovává klávesové příkazy a zavření okna.

### `SnakeGame.step()`

Posouvá hlavu hada o jedno políčko a provádí kontrolu kolize se stěnou, tělem i jídlem.

### `SnakeGame.draw()`

Vykresluje pozadí, stavový pruh, jídlo, všechny segmenty hada a zprávu Game Over.

### `SnakeGame.new_game()`

Obnoví počáteční délku, pozici, směr, barvy a skóre.

### `SnakeGame.create_food()`

Najde všechny volná políčka mimo tělo hada a náhodně jedno z nich vybere pro nové jídlo.

### `SnakeGame.run()`

Spouští hlavní herní smyčku. Smyčka čte vstup, provádí jeden herní krok, vykresluje obrazovku a omezuje rychlost na `FPS` snímků za sekundu.

### `main()`

Vytvoří instanci `SnakeGame` a spustí její hlavní smyčku.

## Konstanty

| Konstanty | Význam |
|---|---|
| `WIDTH` | Šířka hrací plochy |
| `HEIGHT` | Výška hrací plochy |
| `BAR_HEIGHT` | Výška horního stavového pruhu |
| `FPS` | Počet herních kroků za sekundu |
| `BIT_SIZE` | Velikost jednoho segmentu hada a políčka jídla |

## Poznámka k barvám

Při sebrání jídla může program náhodně vybrat červenou, zelenou nebo modrou variantu barvy hada. Konkrétní hodnota barvy se následně omezuje do platného rozsahu 0 až 255.
