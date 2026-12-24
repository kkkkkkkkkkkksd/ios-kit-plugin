# iOS Layout Kit

Набор навыков для работы с iOS-проектом в Codex и Claude Code. Помогает создавать и менять экраны, писать тесты и проводить ревью по соглашениям репозитория.

## Установка в Codex

Выполните в терминале. Codex сам скачает плагин из GitHub.

```sh
codex plugin marketplace add https://github.com/kkkkkkkkkkkksd/ios-kit-plugin.git
codex plugin add ios-layout-kit@ios-kit-git
```

## Первый запуск

Откройте **новый чат Codex в репозитории своего iOS-приложения** и вызовите навык подготовки проекта.

```text
$create-docs
```

Навык изучит код и запишет, как в проекте устроены экраны, навигация, дизайн-система и тесты. Проверьте созданные документы.

## Навыки

Любой навык из таблицы можно вызвать по имени. Например, для ревью введите `$code-review` в Codex или `/ios-layout-kit:code-review` в Claude Code. После имени можно дописать задачу.

| Навык | Что делает |
|---|---|
| [create-docs](skills/create-docs/SKILL.md) | Готовит документацию по коду проекта для первого запуска. |
| [update-docs](skills/update-docs/SKILL.md) | Сверяет документацию с кодом и исправляет устаревшие сведения. |
| [create-screen](skills/create-screen/SKILL.md) | Создаёт экран по макету или задаче и подключает его к навигации. |
| [update-screen](skills/update-screen/SKILL.md) | Меняет вёрстку, состояния и действия существующего экрана или удаляет экран. |
| [add-component](skills/add-component/SKILL.md) | Ищет готовый UI-компонент и при необходимости создаёт переиспользуемый. |
| [bug-fix](skills/bug-fix/SKILL.md) | Находит причину дефекта, исправляет её и проверяет результат. |
| [create-test](skills/create-test/SKILL.md) | Создаёт unit-, UI-, snapshot- или performance-тесты для выбранного поведения. |
| [update-test](skills/update-test/SKILL.md) | Адаптирует существующие тесты к изменениям в коде. |
| [code-review](skills/code-review/SKILL.md) | Проверяет код и вёрстку в ветке, коммите или локальных изменениях. |
| [mentor](skills/mentor/SKILL.md) | Помогает написать код самостоятельно и даёт обратную связь. |
| [improve](skills/improve/SKILL.md) | Разбирает правки в текущем чате и обновляет правила, навыки и чеклисты плагина. Когда важен способ реализации, добавляет пример «до и после» на Swift без привязки к проекту и библиотекам. |

<details>
<summary>Обновление плагина</summary>

```sh
codex plugin marketplace upgrade ios-kit-git
codex plugin add ios-layout-kit@ios-kit-git
codex plugin list --marketplace ios-kit-git --json
```

</details>

## Подробнее

[Настройка проекта и работа с экранами](docs/project.md) · [Тестирование](docs/testing.md) · [Наставник](docs/mentor.md) · [Локальная разработка и диагностика хуков](docs/development.md)
