% Acuan UNPAS: nama akhir penulis pertama (maksimal tiga huruf) dan tahun.
ENTRY
  { author title year journal volume number pages edition publisher address
    booktitle url accessed updated }
  {} { label extra.label sort.text }

INTEGERS { nameptr namesleft longest.width last.extra }
STRINGS { names name last.label next.extra longest.label }

FUNCTION {format.names}
{ author 'names :=
  #1 'nameptr :=
  names num.names$ 'namesleft :=
  ""
    { namesleft #0 > }
    { names nameptr "{vv~}{ll}{, jj}{, f{.}.}" format.name$ 'name :=
      name "others" = { "dkk." 'name := } 'skip$ if$
      nameptr #1 > { ", " * } 'skip$ if$
      name *
      nameptr #1 + 'nameptr :=
      namesleft #1 - 'namesleft :=
    }
  while$
}

FUNCTION {presort}
{ author empty$
    { "Missing author in " cite$ * warning$ cite$ }
    { author #1 "{ll}" format.name$ }
  if$
  purify$ #1 #3 substring$ "u" change.case$
  year empty$
    { "Missing year in " cite$ * warning$ "??" }
    { year #-1 #2 substring$ }
  if$
  * 'label :=
  author #1 "{ll}{, f}" format.name$ purify$ "l" change.case$ " " *
  year * " " * title purify$ "l" change.case$ * 'sort.text :=
  label " " * sort.text * 'sort.key$ :=
}

FUNCTION {initialize.labels}
{ "" 'last.label :=
  "" 'next.extra :=
  "" 'longest.label :=
  #0 'longest.width :=
  #0 'last.extra :=
}

FUNCTION {forward.pass}
{ label last.label =
    { last.extra #1 + 'last.extra :=
      last.extra int.to.chr$ 'extra.label := }
    { "a" chr.to.int$ 'last.extra :=
      "" 'extra.label :=
      label 'last.label := }
  if$
}

FUNCTION {reverse.pass}
{ next.extra "b" = { "a" 'extra.label := } 'skip$ if$
  label extra.label * 'label :=
  label width$ longest.width >
    { label 'longest.label := label width$ 'longest.width := }
    'skip$
  if$
  extra.label 'next.extra :=
  sort.text 'sort.key$ :=
}

FUNCTION {begin.bib}
{ preamble$ empty$ 'skip$ { preamble$ write$ newline$ } if$
  "\begin{thebibliography}{" longest.label * "}" * write$ newline$
}

FUNCTION {output.field}
{ duplicate$ empty$ { pop$ } { ", " write$ write$ } if$ }

FUNCTION {begin.item}
{ newline$
  "\bibitem[" label * "]{" * cite$ * "}" * write$ newline$
  format.names write$
  "``" title * "''" * output.field
}

FUNCTION {output.volume}
{ volume empty$ 'skip$ { "Jilid " volume * output.field } if$ }

FUNCTION {output.pages}
{ pages empty$ 'skip$ { "hlm.~" pages * output.field } if$ }

FUNCTION {end.item}
{ "." write$ newline$ }

FUNCTION {article}
{ begin.item
  journal output.field
  output.volume
  number empty$ 'skip$ { "Nomor " number * output.field } if$
  output.pages
  year output.field
  end.item
}

FUNCTION {book}
{ begin.item
  edition empty$ 'skip$ { "Edisi " edition * output.field } if$
  output.volume
  publisher output.field
  address output.field
  year output.field
  end.item
}

FUNCTION {inproceedings}
{ begin.item
  booktitle output.field
  output.volume
  output.pages
  address output.field
  year output.field
  end.item
}

FUNCTION {misc}
{ begin.item
  accessed empty$
    { "Missing access month/year in " cite$ * warning$ }
    { "diakses: " accessed * output.field }
  if$
  url empty$
    { "Missing URL in " cite$ * warning$ }
    { "\url{" url * "}" * output.field }
  if$
  updated empty$
    { "Missing update month/year in " cite$ * warning$ }
    { "pembaruan: " updated * output.field }
  if$
  end.item
}

FUNCTION {default.type} { misc }

FUNCTION {end.bib}
{ newline$ "\end{thebibliography}" write$ newline$ }

READ
ITERATE {presort}
SORT
EXECUTE {initialize.labels}
ITERATE {forward.pass}
REVERSE {reverse.pass}
SORT
EXECUTE {begin.bib}
ITERATE {call.type$}
EXECUTE {end.bib}
