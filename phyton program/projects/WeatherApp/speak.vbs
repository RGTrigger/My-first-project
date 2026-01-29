
Dim sapi
Set sapi = CreateObject("SAPI.SpVoice")
For Each voice In sapi.GetVoices
    If InStr(voice.GetDescription, "Microsoft Zira") > 0 Then
        Set sapi.Voice = voice
        Exit For
    End If
Next
sapi.Speak WScript.Arguments(0)
