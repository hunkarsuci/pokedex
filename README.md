# pokedex

A small project for converting the images in the Pokedex folder to PNG files.

## Convert images

From the repository root, run:

```bash
python -m pip install -r requirements.txt
python JPGtoPNGconverter2.py Pokedex new
```

The first argument is the input image folder. The second argument is the output
folder. The output folder is created automatically when it does not exist.

Only JPG, JPEG, and PNG files are processed; other files in the input folder
are skipped. Existing outputs are preserved; colliding names receive numeric suffixes.
A corrupt image is reported and the conversion continues. Exit status 1 reports
failed inputs; status 2 reports a missing input directory. Run tests with
`python -m unittest test_converter`.

*Visit https://zerotomastery.io/ for more.*
