# Költségvetés Figyelő Alkalmazás

## Tanuló Információk
**Tanuló Neve:** Hekeli Bálint Máté
**Neptun kód:** V1BUEE

## Projekt Leírás
Ez a Költségvetés Figyelő Alkalmazás egy grafikus Python program, amely lehetővé teszi a felhasználók számára, hogy rögzítsék bevételeiket és kiadásaikat, kiszámolják a jelenlegi egyenleget, és dinamikus diagramokon keresztül megjelenítí a pénzügyi adatokat. Az alkalmazás intuitív felületet biztosít a személyes pénzügyek kezeléséhez, lehetőséget adva a tranzakciók adatainak SQLite adatbázisba történő mentésére és betöltésére.

## Használt Modulok

### Standard Könyvtári Modulok
- **tkinter** - Grafikus felhasználói felület és eseménykezelés
- **sqlite3** - Adatbázis kezelés a tranzakciók adatainak olvasásához és írásához
- **datetime** - Dátum és idő kezelés a tranzakciók időbélyegeihez

### Harmadik Fél Moduljai
- **matplotlib** - Adatvizualizáció és diagram generálás
  - **matplotlib.pyplot** - Ábrázolási felület
  - **matplotlib.backends.backend_tkagg** - Tkinter háttérprogram a diagramok beágyazásához
  - **matplotlib.figure** - Ábra objektum a diagramok létrehozásához

### Egyedi Modulok
- **budget_HB** - Egyedi modul a pénzügyi kezelési logikát tartalmazva

## Használt Függvények

### Egyedi Függvények
- **sum_balance_HB(finance_manager)** - Kiszámolja a jelenlegi egyenleget az összes bevétel összegzésével és az összes kiadás levonásával

### Standard Könyvtári Függvények
- **tkinter függvények**: `tk.Tk()`, `ttk.Frame()`, `ttk.Label()`, `ttk.Entry()`, `ttk.Button()`, `ttk.Radiobutton()`, `messagebox.showerror()`
- **sqlite3 függvények**: `sqlite3.connect()`, `cursor.execute()`, `cursor.fetchall()`, `conn.commit()`, `conn.close()`
- **datetime függvények**: `datetime.now()`, `strftime()`
- **matplotlib függvények**: `plt.Figure()`, `Figure.add_subplot()`, `FigureCanvasTkAgg()`

## Osztályok Leírása

### Finance_HB Osztály (budget_HB.py)
A `Finance_HB` osztály kezeli az összes pénzügyi tranzakciót és az adatmegőrzést. A következő funkcionalitást biztosítja:

- **Inicializálás**: Beállítja a tranzakciók listáját és az SQLite adatbázis kapcsolatot, automatikusan inicializálja az adatbázis táblát és betölti a meglévő adatokat
- **Adatkezelés**: 
  - `init_database()` - Létrehozza az SQLite adatbázist és a tranzakciók tábláját, ha azok nem léteznek
  - `load_data()` - Beolvassa a tranzakciók adatait az SQLite adatbázisból
- **Tranzakció Műveletek**:
  - `add_transaction()` - Hozzáad egy új bevétel vagy kiadás tranzakciót összeggel, leírással és időbélyeggel az adatbázishoz
  - `update_transaction()` - Frissíti egy meglévő tranzakciót az adatbázisban
  - `delete_transaction()` - Töröl egy tranzakciót az adatbázisból
  - `get_transactions()` - Visszaadja az összes tranzakciót
  - `get_income_data()` - Visszaadja az összes bevétel tranzakciót
  - `get_expense_data()` - Visszaadja az összes kiadás tranzakciót

### App Osztály (main.py)
Az `App` osztály a fő alkalmazás vezérlője, amely kezeli a grafikus felhasználói felületet. Kezeli:

- **UI Beállítás**: Létrehozza és konfigurálja az összes GUI elemet, beleértve a bemeneti mezőket, gombokat, címkéket és diagram megjelenítést
- **Eseménykezelés**: 
  - Gombkattintás események a tranzakciók hozzáadásához
  - Billentyűzet események (Enter billentyű) a gyors tranzakció bevitelhez
  - Tranzakció kiválasztás és szerkesztés az Edit Transactions fülön
- **Megjelenítés Frissítés**: 
  - Valós idejű frissíti az egyenleg megjelenítést
  - Dinamikusan frissíti a matplotlib diagramot, amikor új tranzakciókat adnak hozzá
- **Felhasználói Bemenet Validálás**: Biztosítja, hogy az összegek és leírások érvényesek legyenek a tranzakciók feldolgozása előtt

## Projekt Struktúra
```
├── main.py              # Fő alkalmazás belépési pont
├── budget_HB.py         # Egyedi modul Finance_HB osztállyal és sum_balance_HB függvénnyel
├── budget_data.db       # SQLite adatbázis fájl a tranzakciók adatainak tárolásához (automatikusan létrejön)
└── README.md            # Projekt dokumentáció
```

## Funkciók
- Bevétel tranzakciók hozzáadása összeggel és leírással
- Kiadás tranzakciók hozzáadása összeggel és leírással
- Valós idejű egyenleg számítás és megjelenítés
- Dinamikus diagramvizualizáció az egyenleg időbeli változásának mutatására
- Automatikus adatmegőrzés SQLite adatbázisba
- Adatok betöltése SQLite adatbázisból az alkalmazás indításakor
- Tranzakciók szerkesztése és törlése az Edit Transactions fülön keresztül
- Bemenet validálás és hibakezelés
- Felhasználóbarát grafikus felület lapozható fülökkel

## Követelmények
- Python 3.x
- tkinter (általában a Python része)
- matplotlib (telepítés: `pip install matplotlib`)

## Használat
Futtassa az alkalmazást a következő paranccsal:
```bash
py main.py
```

Az alkalmazás grafikus felülettel indul, ahol:
1. Válassza ki a tranzakció típusát (Bevétel vagy Kiadás)
2. Adja meg az összeget
3. Adja meg a leírást
4. Kattintson a "Add Transaction" gombra vagy nyomja meg az Enter billentyűt
5. Tekintse meg az automatikusan frissített egyenleget és diagramot
6. Szerkessze vagy törölje a tranzakciókat az "Edit Transactions" fülön
