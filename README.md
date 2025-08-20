# Juego de la Vida - Conway

El **Juego de la Vida** es un autómata celular diseñado por John Conway en 1970.  
Es un "juego de cero jugadores", donde la evolución se determina a partir de su estado inicial, siguiendo reglas muy simples.

https://www.youtube.com/watch?v=2ssnMkJFqbA

---

## Reglas
1. Una célula viva con **2 o 3** vecinos vivos sobrevive.
2. Una célula muerta con exactamente **3** vecinos vivos revive.
3. En cualquier otro caso, la célula muere o permanece muerta.

---

##  Demo
![Demo del Juego de la Vida](assets/game.gif)

## Instalación y ejecución

```bash
git clone https://github.com/iAmMazapan/game-of-life.git
cd game-of-life
pip install -r requirements.txt
python src/game.py
