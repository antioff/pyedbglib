# pyedbglib: gear-репозиторий для AltLinux (p11)

Пакет `python3-module-pyedbglib`: библиотека Microchip для обмена с отладчиками и программаторами (MPLAB PICkit 4, Snap, nEDBG, Atmel-ICE, JTAGICE3) по USB HID, транспорт для pymcuprog (пакет `python3-module-pymcuprog`, репозиторий рядом).

Upstream: https://github.com/microchip-pic-avr-tools/pyedbglib, лицензия MIT. Зеркало на GitHub: `antioff/pyedbglib` (публичный).

## Как устроен репозиторий

Это клон git upstream (remote `upstream`). Ветка `afalina` начинается с
тега upstream и добавляет только наши файлы:

| Путь | Что это |
|---|---|
| `.gear/rules` | правило `tar: @version@:.`: архив дерева upstream по тегу |
| `.gear/python3-module-pyedbglib.spec` | spec, подробности в комментариях |
| `.gear/tags/` | список тегов upstream для gear (`gear-store-tags -a`) |
| `update-sources.sh` | обновление до нового тега upstream |
| `README-AFALINA.md` | этот файл |

## Сборка и выкладка

```bash
~/aflinux/git/RPM/build-gear.sh pyedbglib
```

Собирает закоммиченное состояние в hasher `~/hasher_p11`, кладёт rpm в
`~/aflinux/repo/x86_64/RPMS.aflinux`, src.rpm в `~/aflinux/repo/srpm`,
пересобирает индексы и пушит ветки и теги на GitHub. Проба без коммита:
`COMMIT=1 ~/aflinux/git/RPM/build-gear.sh pyedbglib`.

## Обновление

Автоматически:

```bash
cd ~/aflinux/git/RPM/pyedbglib
./update-sources.sh        # только слить новый тег, поправить spec, тег gear
./update-sources.sh -c     # то же и сразу сборка с выкладкой
```

Скрипт (общий `../update-upstream-git.sh`) берёт теги из remote
`upstream`, находит новейший тег `<версия>`, сливает его в
`afalina`, ставит `Version`, `Release: alt1`, запись changelog,
обновляет `.gear/tags`, делает коммит и тег `<Version>-<Release>`.

Вручную:

```bash
git fetch --tags upstream
git merge --no-ff НОВАЯ_ВЕРСИЯ
# в .gear/python3-module-pyedbglib.spec: Version, Release: alt1
add_changelog -e "- New version НОВАЯ_ВЕРСИЯ." .gear/python3-module-pyedbglib.spec
gear-store-tags -a
git add -A && gear-commit --no-edit && gear-create-tag
~/aflinux/git/RPM/build-gear.sh pyedbglib
```

Правка только упаковки (spec) при той же версии: `Release` +1
(alt2, alt3 ...), `add_changelog`, коммит, `gear-create-tag`, сборка.

## Что встроено и почему

Ничего: модуль `hid` системный (`python3-module-cython-hidapi`, hidapi из p11), pyserial системный. Зависимости rpm генерирует по import.

Правило: всегда системные библиотеки p11 вместо встроенных копий, где
можно; проверять при каждом обновлении пакета или ветки ALT.
