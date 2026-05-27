# django-wysiwyg-redactor

Fork di [django-redactorjs](https://github.com/douglasmiranda/django-wysiwyg-redactor) mantenuto da [FrankHood](https://github.com/frankhood).

Principali modifiche rispetto all'originale:

- Supporto Python 3.11–3.14 e Django 5.2
- Packaging migrato a `pyproject.toml` (PEP 621)
- Sanitizer HTML riscritto per `html5lib >= 1.1`
- `RedactorEditor.media` corretto per importare i CSS dei plugin Redactor
- Fix URL e view per l'upload di immagini e file

---

## Requisiti

| Dipendenza | Versione minima |
|---|---|
| Python | 3.11 |
| Django | 5.2 |
| html5lib | 1.1 |
| Pillow | qualsiasi *(richiesto solo per upload immagini)* |

---

## Installazione

```bash
pip install django-wysiwyg-redactor
```

Oppure direttamente da git:

```bash
pip install -e git+https://github.com/frankhood/django-wysiwyg-redactor.git#egg=django-wysiwyg-redactor
```

### Configurazione

1. Aggiungi `'redactor'` a `INSTALLED_APPS`.

2. Aggiungi le URL in `urls.py`:

```python
from django.urls import include, path

urlpatterns = [
    path('redactor/', include('redactor.urls')),
]
```

3. Aggiungi le opzioni base in `settings.py`:

```python
REDACTOR_OPTIONS = {'lang': 'en'}
REDACTOR_UPLOAD = 'uploads/'
```

4. Acquista una licenza su <https://imperavi.com/redactor/> e copia la libreria JS/CSS sotto `static/redactor/` del tuo progetto:

```
static/
└── redactor/
    ├── redactor.js
    ├── redactor.min.js
    ├── redactor.css
    ├── redactor.min.css
    └── langs/
        ├── en.js
        └── it.js
```

---

## Utilizzo

### In un modello

```python
from django.db import models
from redactor.fields import RedactorField

class Entry(models.Model):
    title = models.CharField(max_length=250, verbose_name='Title')
    short_text = RedactorField(verbose_name='Text')
```

Con parametri personalizzati:

```python
short_text = RedactorField(
    verbose_name='Text',
    redactor_options={'lang': 'it', 'focus': True},
    upload_to='tmp/',
    allow_file_upload=False,   # disabilita upload file
    allow_image_upload=True,
)
```

### Solo nell'admin

```python
from django import forms
from django.contrib import admin
from redactor.widgets import RedactorEditor
from blog.models import Entry

class EntryAdminForm(forms.ModelForm):
    class Meta:
        model = Entry
        widgets = {
            'short_text': RedactorEditor(),
        }

class EntryAdmin(admin.ModelAdmin):
    form = EntryAdminForm
```

`RedactorEditor` accetta gli stessi parametri di `RedactorField`.

### Plugin

Attiva i plugin Redactor disponibili tramite `redactor_options`:

```python
short_text = RedactorField(
    redactor_options={'plugins': ['table', 'video', 'alignment', 'fontsize']},
)
```

I file JS/CSS dei plugin vanno in `static/redactor/plugins/`.

---

## Impostazioni disponibili

| Setting | Default | Descrizione |
|---|---|---|
| `REDACTOR_OPTIONS` | `{}` | Opzioni globali passate all'editor JS |
| `REDACTOR_UPLOAD` | `'redactor/'` | Directory di upload per immagini e file |
| `REDACTOR_UPLOAD_HANDLER` | `'redactor.handlers.SimpleUploader'` | Handler di upload (vedi sotto) |
| `REDACTOR_FILE_STORAGE` | `'django.core.files.storage.DefaultStorage'` | Storage backend per i file caricati |
| `REDACTOR_AUTH_DECORATOR` | `staff_member_required` | Decoratore di autenticazione per le view di upload |

### Handler di upload disponibili

```python
# Upload standard (nome file originale)
REDACTOR_UPLOAD_HANDLER = 'redactor.handlers.SimpleUploader'

# Rinomina il file con un UUID
REDACTOR_UPLOAD_HANDLER = 'redactor.handlers.UUIDUploader'

# Salva in una directory basata sulla data corrente (es. 2024/3/28/)
REDACTOR_UPLOAD_HANDLER = 'redactor.handlers.DateDirectoryUploader'
```

---

## Sviluppo e test

### Requisiti

```bash
pip install -e ".[test]"
```

### Esecuzione dei test (locale)

```bash
python runtests.py
```

### Esecuzione dei test con tox (locale)

Richiede Python 3.11, 3.12, 3.13 e 3.14 disponibili sul sistema:

```bash
tox
# oppure un singolo ambiente
tox -e py312-django52
```

### Esecuzione dei test con Docker

Il repository include un `Dockerfile` e un `docker-compose.yml` che eseguono
la matrice completa **py311 × py312 × py313 × py314 × django52** in parallelo,
senza dover installare le versioni Python localmente.

```bash
# Build dell'immagine (una volta sola, o dopo modifiche al Dockerfile/deps)
docker compose build

# Lancia tutti e 4 gli ambienti in parallelo
docker compose up
```

Per eseguire un singolo ambiente:

```bash
docker compose run --rm tox tox -e py312-django52
```

Per accedere a una shell nel container:

```bash
docker compose run --rm tox bash
```

---

## Versione Redactor-js

Testato con la versione **3.0.11** di redactor-js.
