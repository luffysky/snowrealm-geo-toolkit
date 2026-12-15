#!/bin/sh
# GEO Toolkit — optional CLI installer for macOS/Linux.
# Creates a `geo` shim in ~/.local/bin so you can type `geo` from
# anywhere. No sudo, no network, does not modify your shell config.
# Safe to re-run (idempotent). Undo: rm ~/.local/bin/geo
#
# Run from the bundle folder:  sh install.sh
set -eu

bundle=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
geo_py="$bundle/geo.py"
if [ ! -f "$geo_py" ]; then
    echo "geo.py not found next to this installer: $geo_py" >&2
    echo "Run install.sh from inside the GEO Toolkit bundle folder." >&2
    exit 1
fi

bin_dir="$HOME/.local/bin"
mkdir -p "$bin_dir"

shim="$bin_dir/geo"
cat > "$shim" <<EOF
#!/bin/sh
exec python3 "$geo_py" "\$@"
EOF
chmod +x "$shim"

echo "Installed: $shim"
echo "It runs:   python3 \"$geo_py\" ..."

case ":$PATH:" in
    *":$bin_dir:"*)
        echo ""
        echo "Done. Try:  geo --help"
        ;;
    *)
        echo ""
        echo "$bin_dir is not on your PATH yet, so bare 'geo' will not resolve."
        echo "Add this line to your shell profile (~/.zshrc or ~/.bashrc):"
        echo ""
        echo "  export PATH=\"\$HOME/.local/bin:\$PATH\""
        echo ""
        echo "Then open a new terminal and try:  geo --help"
        echo "(This installer deliberately does not edit your shell config.)"
        ;;
esac
