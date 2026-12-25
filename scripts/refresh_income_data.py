"""Write data/income/*.csv: income per person in three datasets, with the same columns and country names.

The home page notebook (notebooks/why-are-some-countries-richer.ipynb) loads each file with one line of code, and a student
changes the dataset by changing the file name. Every file has the columns iso3, country, region, year, gdppc. Names and
regions come from the book's data/appA/countries.csv, so "Bolivia" or "South Korea" is the same word in every file.

  maddison.csv  Maddison Project Database 2023, 2022 international dollars, 1870-2022 (the book's data/ch03/maddison_world.csv)
  pwt.csv       Penn World Table 11.0, 2021 international dollars, 1950-2023 (the book's data/ch03/pwt_income.csv)
  wdi.csv       World Development Indicators, NY.GDP.PCAP.PP.KD, 2021 international dollars, from 1990 (World Bank API)

The Global Macro Database is not here on purpose: its terms ask not to re-host it, so the notebook reads it from its own source.

python3 scripts/refresh_income_data.py [--book ../macro102-site] [--out data/income] [--only wdi]
"""
import argparse, csv, io, json, urllib.request
from pathlib import Path
R = Path(__file__).resolve().parents[1]
BOOK = 'https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/'
WDI = 'https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.KD?format=json&per_page=20000'
MISSING = {'AIA': ('Anguilla', 'Latin America & Caribbean'), 'MSR': ('Montserrat', 'Latin America & Caribbean')}   # in PWT, not in countries.csv

def fetch(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'macro102-hub-data/1.0'})
    with urllib.request.urlopen(request, timeout=120) as r: return r.read().decode('utf-8-sig')

def main():
    p = argparse.ArgumentParser(); p.add_argument('--book'); p.add_argument('--out', default=str(R/'data/income')); p.add_argument('--only', choices=['maddison', 'pwt', 'wdi'])
    a = p.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    book = lambda path: list(csv.DictReader(io.StringIO((Path(a.book)/path).read_text(encoding='utf-8-sig') if a.book else fetch(BOOK + path))))
    names = {**{r['iso3']: (r['country'], r['region']) for r in book('data/appA/countries.csv')}, **MISSING}
    def write(name, rows):   # rows: (iso3, year, dollars per person)
        if a.only and a.only != name: return
        rows = sorted((names[iso][0], iso, names[iso][1], int(year), round(float(value))) for iso, year, value in rows)
        assert len({(iso, year) for _, iso, _, year, _ in rows}) == len(rows), f'{name}: a country and year appear twice'
        with open(out/f'{name}.csv', 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f, lineterminator='\n'); w.writerow(['iso3', 'country', 'region', 'year', 'gdppc'])
            w.writerows((iso, country, region, year, value) for country, iso, region, year, value in rows)
        print(f'{name}.csv: {len(rows)} rows, {len({r[1] for r in rows})} countries, {min(r[3] for r in rows)} to {max(r[3] for r in rows)}')
    if a.only in (None, 'maddison'): write('maddison', [(r['iso3'], r['year'], r['gdppc']) for r in book('data/ch03/maddison_world.csv')])
    if a.only in (None, 'pwt'): write('pwt', [(r['iso3'], r['year'], r['gdp_pc']) for r in book('data/ch03/pwt_income.csv')])
    if a.only in (None, 'wdi'):
        info, rows = json.loads(fetch(WDI)); assert info['pages'] == 1, info
        print('World Development Indicators, last updated', info['lastupdated'], '|', rows[0]['indicator']['value'])
        real = {iso for iso, (_, region) in names.items() if region != 'Historical units'}   # the World Bank's groups of countries are left out
        write('wdi', [(r['countryiso3code'], r['date'], r['value']) for r in rows if r['value'] is not None and r['countryiso3code'] in real])
if __name__ == '__main__': main()
