@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "JAVA=java.exe"
if defined JAVA_HOME set "JAVA=%JAVA_HOME%\bin\java.exe"
"%JAVA%" -XshowSettings:properties -version 2>&1 | findstr /l /c:"java.specification.version = 17" >nul
if errorlevel 1 goto :missing
if not exist "mods\create-1.20.1-6.0.8.jar" goto :missing
if not exist "server.properties" goto :missing
if not exist "libraries\net\minecraftforge\forge\1.20.1-47.4.32\win_args.txt" goto :missing
findstr /x /l "server-ip=127.0.0.1" server.properties >nul || goto :missing
findstr /x /l "server-port=25585" server.properties >nul || goto :missing
findstr /x /l "online-mode=true" server.properties >nul || goto :missing
findstr /x /l "white-list=true" server.properties >nul || goto :missing
echo Local test only. Address 127.0.0.1:25585
echo Console commands: whitelist add YourName   and   stop
"%JAVA%" -Xms384M -Xmx2350M -XX:ActiveProcessorCount=3 -Dfile.encoding=UTF-8 @libraries/net/minecraftforge/forge/1.20.1-47.4.32/win_args.txt --port 25585 nogui
set "RC=%ERRORLEVEL%"
popd
exit /b %RC%
:missing
echo Check Java 17, Forge, local bind and whitelist. See README.md.
popd
exit /b 1
