import re
p='src/ShellCheck/Analytics.hs'
s=open(p).read()
a=s.index('    extendsPath word =\n'); b=s.index('    notify id = warn id 2123')
s=s[:a]+r'''    -- Whether $PATH is kept, and joined by a variable or by a modifier
    -- like ${PATH:+:} that may contain the separator.
    extendsPath word =
        any ("PATH" `elem`) names &&
        (any (any suppliesColon) expansions || any (any isJoined . pairs) names)
      where
        wordParts = nestedParts word
        expansions = map (mapMaybe expansionString) wordParts
        names = map (map (maybe "" getBracedReference . expansionString)) wordParts
        pairs list = zip list $ drop 1 list
        isJoined (x, y) = x /= "" && y /= "" && (x == "PATH") /= (y == "PATH")
        suppliesColon s = getBracedModifier s `matches` re
    re = mkRegex "^:?[-+=].*:"

    nestedParts word =
        let parts = getWordParts word
        in parts : concat [nestedParts inner | T_DollarBraced _ _ inner <- parts]
    expansionString (T_DollarBraced _ _ word) = Just . concat $ oversimplify word
    expansionString _ = Nothing

'''+s[b:]
open(p,'w').write(s)
