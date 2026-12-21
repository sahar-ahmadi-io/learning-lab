# Learning Lab: revisiting optics principles

This project has two goals for me:

- To finally get comfortable with GitHub, a platform I avoided for a long time.
- To revisit the fundamentals of optics I once learned and explain each principle as simply as I can, with a small interactive simulation you can play with.

  I am building it with the help of AI

  
## See it live

All topics covered so far can be found here: **[sahar-ahmadi-io.github.io/learning-lab](https://sahar-ahmadi-io.github.io/learning-lab/)**



## How topics are added

Each topic is one marimo notebook in the `apps/` folder.

1. Write the notebook: `marimo edit apps/<topic>.py`
2. Add a card for it in `topics.json`
3. Commit and push. GitHub rebuilds the site automatically.

To preview the whole site on my own computer first:

```bash
pip install -r requirements.txt
python build.py
python -m http.server -d _site 8000
```


## Licence

The written content of the pages (the explanations, examples and their
presentation) is released under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): you are welcome to
share and adapt it, as long as you credit me.

The code, written with the help of AI, is released under the [MIT Licence](LICENSE).
