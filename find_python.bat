@echo off
echo Searching for Python installations...
where python
echo.
echo Found Python locations:
for /f "delims=" %%i in ('where python 2^>nul') do echo %%i
echo.
echo Testing each Python:
for /f "delims=" %%i in ('where python 2^>nul') do (
    echo Testing: %%i
    "%%i" -c "print('Python works: ' + __import__('sys').version)" 2>&1
)
pause