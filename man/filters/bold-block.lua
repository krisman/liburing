-- SPDX-License-Identifier: LGPL-2.0-or-later
-- Generated with Gemini 3.5

function CodeBlock(el)
  local code_text = el.text

  return pandoc.BlockQuote({
    pandoc.Para({ pandoc.Strong(pandoc.Str(code_text)) })
  })
end

function Code(el)
  return pandoc.Strong(el)
end