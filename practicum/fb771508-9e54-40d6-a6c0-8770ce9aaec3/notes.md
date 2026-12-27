# Урок «Новый интерфейс для проекта»

- **Спринт 3 / Тема 3 «Python: новый уровень» / Урок 9 из 10**
- **Источник:** https://practicum.yandex.ru/learn/ap-backend-st/courses/5a35d2af-c2b9-46f2-a7d3-9d0e429ba39c/sprints/1085328/topics/bcf1707b-44c0-4167-8388-a343369a3184/lessons/fb771508-9e54-40d6-a6c0-8770ce9aaec3/

## Теория

- Игра «Крестики-нолики» переводится на графический интерфейс с библиотекой **pygame**.
- В уроке приведён код окна и отрисовки поля: `CELL_SIZE`, `draw_lines()`, `draw_figures(board)`.
- В цикле обработки событий `pygame.event.get()`:
  - `pygame.QUIT` — закрытие окна;
  - `pygame.MOUSEBUTTONDOWN` — клик мыши: координаты `event.pos`, номер клетки
    `mouse_x // CELL_SIZE`, `mouse_y // CELL_SIZE`;
  - если клетка свободна — `game.make_move()`, проверка победы/ничьей, смена игрока, `draw_figures()`;
  - `pygame.display.update()` обновляет окно, `pygame.quit()` завершает работу.
- Документация pygame: `python -m pygame.docs` (в активированном окружении).

## Статус

Теоретический урок с самостоятельным заданием «Готово»; все разделы раскрыты, платформа отметила урок как изученный.
