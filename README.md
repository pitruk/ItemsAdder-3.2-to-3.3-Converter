# ItemsAdder 3.2 → 3.3 Resourcepack Converter

This script converts the legacy ItemsAdder **3.2 pack structure** into the updated **3.3 format**, automatically generating the correct directory layout inside the `contents/` folder.

It is safe, non-destructive, and does not modify any files — everything is copied into the new structure.

---

## ✨ Features

- Converts all configuration files:
  ```
  data/items_packs/{pack}/*.yml  
  →  
  contents/{pack}/config/*.yml
  ```

- Converts resource pack assets:
  ```
  data/resource_pack/assets/{pack}/...  
  →  
  contents/{pack}/resourcepack/assets/{pack}/...
  ```

- Automatically creates all required folder structures
- Supports multiple packs inside `items_packs/` and `resource_pack/assets/`
- Uses clean and minimal Python standard library only
- Includes argparse for easy terminal use

---

## 📁 Example Folder Mapping

### **Input (ItemsAdder 3.2)**

```
data/
 ├─ items_packs/
 │   ├─ my_items/
 │   │   ├─ items.yml
 │   │   ├─ recipes.yml
 │   │   └─ other_config.yml
 └─ resource_pack/
     └─ assets/
         └─ my_items/
             ├─ textures/
             └─ models/
```

### **Output (ItemsAdder 3.3)**

```
contents/
 └─ my_items/
     ├─ config/
     │   ├─ items.yml
     │   ├─ recipes.yml
     │   └─ other_config.yml
     └─ resourcepack/
         └─ assets/
             └─ my_items/
                 ├─ textures/
                 └─ models/
```

---

## 🚀 Usage

### Simple usage:

```bash
python3 convert.py
```

### Specify custom input/output paths:

```bash
python3 convert.py -i path/to/data -o path/to/contents
```

### Arguments

| Flag | Description | Default |
|------|-------------|---------|
| `-i`, `--input` | Path to the ItemsAdder 3.2 `data` folder | `data` |
| `-o`, `--output` | Path to output ItemsAdder 3.3 folder | `contents` |

---

## 🛠 Requirements

- Python **3.7+**
- No external dependencies  

---

## 📦 Included Files

```
convert.py     # Main converter script
README.md      # Documentation
.gitignore     # Basic Python ignores
```

---

## 📝 License

Released under the **MIT License** — feel free to use, modify, and distribute.

---

## ❤️ Contributions

Pull requests and suggestions are welcome!
