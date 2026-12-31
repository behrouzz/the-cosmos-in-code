# The Cosmos in Code

*A Practical Guide to Astronomical Data, Astrometry and Cosmology with Python*

This repository contains the Python code of the book *The Cosmos in Code*, by Behrouz Safari. News and updates of the book are on the author's website: https://behrouzz.github.io/

There is one folder for each chapter, and one script for each code example of the book. The scripts are named after the section of the chapter and the number of the example in that section: for example, `04-distances-2.py` is the second example of the section on distances. When an example uses the results of earlier examples of the same section, their code is included at the top of the script, so that every script can be run on its own.

| Folder | Chapter | Scripts |
|---|---|---|
| [`01-foundations`](01-foundations) | Foundations | 13 |
| [`02-astropy-fundamentals`](02-astropy-fundamentals) | Astropy fundamentals | 74 |
| [`03-catalogs-and-databases`](03-catalogs-and-databases) | Catalogs and databases | 35 |
| [`04-gaia-dr4`](04-gaia-dr4) | Gaia DR4 | 18 |
| [`05-sdss`](05-sdss) | The Sloan Digital Sky Survey | 23 |
| [`06-earth-orientation`](06-earth-orientation) | Earth orientation parameters | 11 |
| [`07-sofa`](07-sofa) | Standards of Fundamental Astronomy (SOFA) | 56 |
| [`08-introduction-to-cosmology`](08-introduction-to-cosmology) | Introduction to cosmology | 9 |
| [`09-cosmology-with-astropy`](09-cosmology-with-astropy) | Cosmology with Astropy | 27 |

## Installation

The code was run with Python 3.14 and Astropy 8.0. Install the packages with:

```
pip install -r requirements.txt
```

## Running the scripts

Run each script from its own folder, for example:

```
cd 09-cosmology-with-astropy
python 04-distances.py
```

Some scripts save files, such as downloaded tables, and read them back, so they must be run from their folder. Most scripts query online services, such as the Gaia Archive, SIMBAD and the SDSS SkyServer, so they need an internet connection. The services may give slightly different results from those printed in the book, which were obtained in December 2026.

## Licence

The code is distributed, like the book, under the Creative Commons Attribution 4.0 International licence (CC BY 4.0): you may copy, share and adapt it, for any purpose, provided that you give appropriate credit. See [LICENSE](LICENSE).
