# local whisper api
## feat. docker

</br>
<code>download .zip file</code>
</br>
<code>go to your download .zip file</code>
</br>
<code># bash</code>
</br>
<code>docker build -t whisper-api .</code>
</br>
<code>docker run -d -p 9090:9090 --name whisper-api-server whisper-api</code>
</br>
<code>docker logs -f whisper-api-server</code>