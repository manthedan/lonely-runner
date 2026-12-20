-- Keep standalone PDFs independent of repository-relative destinations.
-- Pandoc has already separated code, math, and image nodes from links.
function Link(link)
  if not link.target:match("^https?://") then
    return pandoc.Emph(link.content)
  end
end
