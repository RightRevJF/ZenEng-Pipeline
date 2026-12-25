"""Research vectors, 25 Dec: OPEN_QUESTIONS 9 worked both ways on song 4. Is a figure repeated a step higher inside a
line a line end (the return cue) or a repeat inside one line (the inner figures)? Every quantity on both readings."""
from one_page_check import song4, check
from found_lines import flatten
from the_return import cut_with_return
from the_ear_check import ear
lines, why = cut_with_return(flatten(song4))
check(song4, "song 4, six written lines (the inner repeat inside the line)"); ear(song4, "song 4, six lines")
check(lines, "song 4, twelve lines (the inner repeat as a line end)"); ear(lines, "song 4, twelve lines")
