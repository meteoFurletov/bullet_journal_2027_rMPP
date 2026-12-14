# Fonts

The journal uses two families, as [Atelier](https://github.com/meteoFurletov/meteofurletov-website/blob/main/src/styles/atelier/GUIDELINES.md) does. Both are under the SIL Open Font License 1.1. They come from [Google Fonts](https://github.com/google/fonts) at commit `99c71a05dd6b9e1224bd42d3ecef52ad91f72f65`.

| File | Source |
| --- | --- |
| `LibreCaslonDisplay-Regular.ttf` | `ofl/librecaslondisplay/LibreCaslonDisplay-Regular.ttf`, unchanged. Version 1.100. |
| `Lexend-Regular.ttf` | Static instance at weight 400 of `ofl/lexend/Lexend[wght].ttf`. Version 1.007. |
| `Lexend-Medium.ttf` | The same, at weight 500. |
| `Lexend-SemiBold.ttf` | The same, at weight 600. |
| `OFL-LibreCaslonDisplay.txt` | `ofl/librecaslondisplay/OFL.txt`, unchanged. |
| `OFL-Lexend.txt` | `ofl/lexend/OFL.txt`, unchanged. |

reportlab cannot pick a weight from a variable font, so the three Lexend files were made with fontTools 4.69.1:

```
fonttools varLib.instancer "Lexend[wght].ttf" wght=400 --update-name-table -o Lexend-Regular.ttf
fonttools varLib.instancer "Lexend[wght].ttf" wght=500 --update-name-table -o Lexend-Medium.ttf
fonttools varLib.instancer "Lexend[wght].ttf" wght=600 --update-name-table -o Lexend-SemiBold.ttf
```

The Lexend licence reserves the name "RevReading Lexend". The instances are named Lexend, which is not reserved. The Libre Caslon Display licence reserves no name.
