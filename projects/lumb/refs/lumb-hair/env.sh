BL="/b/Program Files/Blender Foundation/Blender 5.3/blender.exe"
ram(){ powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)" | tr -d '\r'; }
blend(){ local f=$(ram); [ "$f" -gt 6000 ] || { echo "STOP: low RAM $f"; return 1; }; nice -n 15 "$BL" -b -t ${TH:-4} --factory-startup --python-exit-code 1 -P "$@" 2>&1 | grep -E 'INFO|Error|line '; }
A=B:/Users/confo/repos/lumb/Assets/Art/Player
