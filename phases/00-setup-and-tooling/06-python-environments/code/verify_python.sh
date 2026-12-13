#!/bin/bash
# Falsch: Python-Code direkt in der Shell ausführen
echo "=== FALSCH ==="
echo " Dies funktioniert NICHT:"
echo "   import sys"
echo "   print('Hello')"
echo ""
echo " Fehler: zsh: command not found: import"

echo ""
echo "=== RICHTIG ==="
echo ""

# Variante 1: python3 -c für Einzeiler
echo "1. Einzeiler mit python3 -c:"
python3 -c "import sys; print(f'Python {sys.version}')"

echo ""
# Variante 2: Code in Datei schreiben und ausführen
echo "2. Code in Datei und ausführen:"

# Datei erstellen
cat > /tmp/test_numpy.py << 'EOF'
import sys
print(f"Python {sys.version}")

import numpy as np
print(f"NumPy {np.__version__}")
a = np.array([1, 2, 3])
print(f"Vector: {a}, dot product with itself: {np.dot(a, a)}")
EOF

# Ausführen
python3 /tmp/test_numpy.py

echo ""
echo "=== Python vs Shell ==="
echo " Shell (zsh/bash) = Kommandozeile für System-Befehle"
echo " Python = Programmiersprache mit eigenem Interpreter"
echo " Du brauchst IMMER den Interpreter (python3) um Python-Code auszuführen!"