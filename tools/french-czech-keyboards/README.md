# FCY / FCZ – French Czech Keyboards

![Kocour v Paříži zápasí s klávesnicí AZERTY](images/kocour-v-parizi.png)

*Ilustrace vytvořená pomocí AI.*

Francouzské znaky přímo na české klávesnici pro Windows. **FCY** zachovává QWERTY, **FCZ** používá QWERTZ. Původní klávesnice zůstávají dostupné.

**Autor:** Martin Bartovský · [martin@bartovsky.com](mailto:martin@bartovsky.com) · [bartovsky.com](https://bartovsky.com)

## Stažení a instalace

**[Stáhnout instalátor 1.1.2 pro Windows](https://github.com/MartinBartovsky/work/raw/refs/heads/main/tools/french-czech-keyboards/FCY-FCZ-Setup-1.1.2.exe)**

1. Stáhněte soubor `FCY-FCZ-Setup-1.1.2.exe` a otevřete jej dvojklikem.
2. Vyberte FCY, FCZ nebo obě varianty.
3. Klikněte na zelené **Nainstalovat** a potvrďte oprávnění správce.
4. Přepínejte klávesnice pomocí **Win + mezerník** nebo přes indikátor jazyka na hlavním panelu.
5. Pokud se nové rozložení neobjeví, odhlaste se a znovu přihlaste, případně restartujte Windows.

Instalátor je pro Windows na procesorech Intel/AMD (x64 a x86), nikoli ARM64. Vyžaduje Windows PowerShell a .NET Framework 4.5 nebo novější. Praktické ověření instalace a psaní proběhlo na autorově počítači s Windows x64; ostatní konfigurace nebyly ověřeny.

Instalátor zatím není digitálně podepsaný. Windows proto může zobrazit neznámého vydavatele nebo upozornění SmartScreen. Stahujte pouze z tohoto repozitáře; nevypínejte ochranu Windows. Pokud firemní pravidla instalaci blokují, obraťte se na správce.

## Mapování

Znaky v prvním sloupci označují původní české klávesy. Mapování je u obou variant stejné; liší se poloha Y/Z.

| Česká klávesa | Výsledek |
|---|---|
| ě | è |
| š | ê |
| č | ç |
| ř | à |
| ž | â |
| ý | ô |
| á | ä |
| í | î |
| é | é |
| ú | ù |
| ů | û |

| Zkratka | Výsledek |
|---|---|
| AltGr + D | ë |
| AltGr + I | ï |
| AltGr + U | ü |
| AltGr + O | œ |
| AltGr + A | æ |
| AltGr + Y | ÿ |
| AltGr + E | € |

**AltGr** je pravý Alt. U zkratek se řiďte písmenem ve zvoleném rozložení, zejména Y na FCZ.

- Velká francouzská písmena na základních klávesách pište se zapnutým **Caps Lock**.
- Velká písmena ze zkratek pište pomocí **AltGr + Shift + písmeno**.
- **Shift** na horní řadě zachovává číslice.
- Přehled je také pod tlačítkem **Rozložení kláves** v instalátoru.

Rychlý test: `è ê ç à â ô ä î é ù û œ`. Klávesa napravo od T píše na FCY `y`, na FCZ `z`.

## Odinstalace

1. Přepněte na původní klávesnici a zavřete aplikace používající FCY/FCZ.
2. Znovu otevřete stejný instalátor a vyberte rozložení, které chcete odebrat.
3. Klikněte na červené **Odinstalovat** a potvrďte oprávnění správce.
4. Pokud jsou soubory stále používané, restartujte Windows a odebrání zopakujte.

## Když něco nefunguje

- Název rozložení hledejte v nabídce Win + mezerník; jazyk, pod kterým je uvedeno, se může podle nastavení počítače lišit.
- Pokud instalátor najde jiné soubory se stejným názvem, z bezpečnostních důvodů je nepřepíše. Nejprve použijte odinstalátor odpovídající starší verze.
- Při chybě instalátor zobrazí cestu k protokolu `installation.log` ve složce `%LOCALAPPDATA%\FrenchCzechKeyboards\Setup`.

## Obsah a zdroje

- `FCY-FCZ-Setup-1.1.2.exe`: samostatný instalátor, nic dalšího nestahuje.
- `SHA256SUMS.txt`: kontrolní součet instalačního souboru.
- `source/ClickSetup.cs`: české uživatelské rozhraní.
- `source/French-Czech-Keyboards/Setup.ps1`: instalace a odebrání s kontrolou souborů.
- `source/French-Czech-Keyboards/FCY` a `FCZ`: hotové knihovny x64/x86/WOW64 a zdroje rozložení KLC/C.
- `source/build.ps1`: sestavení instalačního EXE z přiložených knihoven; spusťte ve Windows PowerShellu. Neinstaluje klávesnice. Pro změny samotného mapování je potřeba knihovny znovu sestavit, například nástrojem Microsoft Keyboard Layout Creator, a aktualizovat jejich kontrolní součty.

Instalátor nepřidává aplikaci do seznamu Nainstalované aplikace; pro odebrání si ponechte instalační EXE. Úpravy vzhledu 1.1.1 a přehled mapování 1.1.2 nemění knihovny klávesnic.
