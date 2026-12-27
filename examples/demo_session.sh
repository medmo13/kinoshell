#!/usr/bin/env bash
printf "\033[1;36m=== KinoShell Flight Recorder Demo ===\033[0m\n"
printf "\033[90mhost:\033[0m linux-x86_64  \033[90mcodec:\033[0m ffv1-v3.4-rgb8-crc32\n\n"
sleep 0.15

printf "\033]133;A\007\033[34m[1/4]\033[0m Loading workspace graph...\033]133;C\007\n"
sleep 0.18
printf "\033[32m  OK\033[0m parsed 48 modules in 1.2 ms\033]133;D;0\007\n"
sleep 0.18

printf "\033]133;A\007\033[34m[2/4]\033[0m Running typecheck & ownership pass...\033]133;C\007\n"
sleep 0.20
printf "\033[33m  WARN\033[0m unused import in vendor/cache.blood:11\033]133;D;0\007\n"
sleep 0.18

printf "\033]133;A\007\033[34m[3/4]\033[0m Executing integration suite...\033]133;C\007\n"
sleep 0.22
printf "\033[1;41;97m ERROR \033[0m \033[1;31mpanic at parser.blood:42: unexpected EOF in block\033[0m\n"
printf "\033[31m  trace:\033[0m frame#0 parse_stmt -> frame#1 parse_module -> abort\033]133;D;1\007\n"
sleep 0.25

printf "\033]133;A\007\033[34m[4/4]\033[0m Auto-rollback & recovery...\033]133;C\007\n"
sleep 0.18
printf "\033[1;32m  PASS\033[0m snapshot restored cleanly (0 bytes lost)\033]133;D;0\007\n"
printf "\n\033[1;35mQuery anytime:\033[0m kinoshell query demo.db \"panic\" --export-png frames/\n"
sleep 0.12
