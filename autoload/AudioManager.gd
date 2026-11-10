extends Node

## Crown Rush: Arena Showdown - AudioManager Autoload
## Procedural, self-contained chiptune/arcade audio synthesis engine for Godot 4.7.
## Provides SFX and upbeat looping background music with zero external dependencies.

var music_player: AudioStreamPlayer
var sfx_pool: Array[AudioStreamPlayer] = []
const POOL_SIZE: int = 10

var sound_streams: Dictionary = {}

func _ready() -> void:
	# Configure Music Player
	music_player = AudioStreamPlayer.new()
	music_player.bus = "Master"
	add_child(music_player)
	
	# Configure SFX Player Pool
	for i in range(POOL_SIZE):
		var p: AudioStreamPlayer = AudioStreamPlayer.new()
		p.bus = "Master"
		add_child(p)
		sfx_pool.append(p)
		
	# Synthesize all sound effects and music tracks in memory
	_synthesize_all_audio()
	
	# Apply initial volume settings from GameState
	update_volumes()
	
	# Start background music
	start_music()

## Updates audio levels and mutes based on GameState settings
func update_volumes() -> void:
	if not is_instance_valid(music_player):
		return
	var sfx_vol_db: float = linear_to_db(GameState.sfx_volume) if GameState.sfx_enabled else -80.0
	var music_vol_db: float = linear_to_db(GameState.music_volume) if GameState.music_enabled else -80.0
	
	music_player.volume_db = music_vol_db
	if not GameState.music_enabled and music_player.playing:
		music_player.stop()
	elif GameState.music_enabled and not music_player.playing and sound_streams.has("bgm"):
		music_player.play()
		
	for p in sfx_pool:
		p.volume_db = sfx_vol_db

## Plays a designated sound effect from the pool
func play_sfx(sfx_name: String, pitch_scale: float = 1.0, volume_offset: float = 0.0) -> void:
	if not GameState.sfx_enabled:
		return
	if not sound_streams.has(sfx_name):
		return
		
	for p in sfx_pool:
		if not p.playing:
			p.stream = sound_streams[sfx_name]
			p.pitch_scale = pitch_scale
			p.volume_db = linear_to_db(GameState.sfx_volume) + volume_offset
			p.play()
			return
			
	# If all pool players are busy, steal the oldest one
	var fallback: AudioStreamPlayer = sfx_pool[0]
	fallback.stream = sound_streams[sfx_name]
	fallback.pitch_scale = pitch_scale
	fallback.volume_db = linear_to_db(GameState.sfx_volume) + volume_offset
	fallback.play()

# Convenience SFX triggers
func play_click() -> void:
	play_sfx("click", randf_range(0.95, 1.05))

func play_shoot() -> void:
	play_sfx("shoot", randf_range(0.9, 1.1))

func play_collect() -> void:
	play_sfx("collect", randf_range(0.95, 1.15))

func play_powerup() -> void:
	play_sfx("powerup", 1.0)

func play_boost() -> void:
	play_sfx("boost", randf_range(0.95, 1.05))

func play_hit() -> void:
	play_sfx("hit", randf_range(0.85, 1.15))

func play_explosion() -> void:
	play_sfx("explosion", randf_range(0.9, 1.05))

func play_victory() -> void:
	play_sfx("victory", 1.0)

func play_defeat() -> void:
	play_sfx("defeat", 1.0)

func start_music() -> void:
	if sound_streams.has("bgm") and GameState.music_enabled:
		music_player.stream = sound_streams["bgm"]
		if not music_player.playing:
			music_player.play()

func stop_music() -> void:
	if music_player.playing:
		music_player.stop()

# ==============================================================================
# Procedural Audio Waveform Synthesis (16-bit PCM WAV)
# ==============================================================================

func _synthesize_all_audio() -> void:
	sound_streams["click"] = _generate_tone_wav(0.05, 880.0, 440.0, "sine", 0.7)
	sound_streams["shoot"] = _generate_shoot_wav()
	sound_streams["collect"] = _generate_arpeggio_wav([523.25, 659.25, 783.99, 1046.5], 0.05, 0.6)
	sound_streams["powerup"] = _generate_sweep_wav(0.35, 300.0, 1100.0, 0.7)
	sound_streams["boost"] = _generate_boost_wav()
	sound_streams["hit"] = _generate_tone_wav(0.12, 180.0, 60.0, "square", 0.6)
	sound_streams["explosion"] = _generate_explosion_wav()
	sound_streams["victory"] = _generate_fanfare_wav(true)
	sound_streams["defeat"] = _generate_fanfare_wav(false)
	sound_streams["bgm"] = _generate_arcade_bgm()

func _create_wav_stream(pcm_data: PackedByteArray, sample_rate: int = 22050, loop: bool = false) -> AudioStreamWAV:
	var wav: AudioStreamWAV = AudioStreamWAV.new()
	wav.format = AudioStreamWAV.FORMAT_16_BITS
	wav.mix_rate = sample_rate
	wav.stereo = false
	wav.data = pcm_data
	if loop:
		wav.loop_mode = AudioStreamWAV.LOOP_FORWARD
		wav.loop_begin = 0
		wav.loop_end = pcm_data.size() / 2
	else:
		wav.loop_mode = AudioStreamWAV.LOOP_DISABLED
	return wav

func _generate_tone_wav(duration: float, start_freq: float, end_freq: float, wave_type: String = "sine", max_vol: float = 0.8) -> AudioStreamWAV:
	var rate: int = 22050
	var total_samples: int = int(duration * rate)
	var bytes: PackedByteArray = PackedByteArray()
	bytes.resize(total_samples * 2)
	
	var phase: float = 0.0
	for i in range(total_samples):
		var t: float = float(i) / float(total_samples)
		var freq: float = lerp(start_freq, end_freq, t)
		var envelope: float = (1.0 - t) * max_vol
		
		phase += (freq * TAU) / rate
		var sample: float = 0.0
		if wave_type == "sine":
			sample = sin(phase)
		elif wave_type == "square":
			sample = 1.0 if sin(phase) >= 0.0 else -1.0
		elif wave_type == "saw":
			sample = fmod(phase / TAU, 1.0) * 2.0 - 1.0
			
		var val16: int = int(clampf(sample * envelope, -1.0, 1.0) * 32767.0)
		bytes.encode_s16(i * 2, val16)
		
	return _create_wav_stream(bytes, rate, false)

func _generate_shoot_wav() -> AudioStreamWAV:
	var rate: int = 22050
	var duration: float = 0.18
	var total_samples: int = int(duration * rate)
	var bytes: PackedByteArray = PackedByteArray()
	bytes.resize(total_samples * 2)
	
	var phase: float = 0.0
	for i in range(total_samples):
		var t: float = float(i) / float(total_samples)
		var freq: float = lerp(450.0, 80.0, t * t)
		phase += (freq * TAU) / rate
		var tone: float = sin(phase) * 0.65
		var noise: float = (randf() * 2.0 - 1.0) * (1.0 - t) * 0.45
		var env: float = (1.0 - t) * 0.85
		var val: float = (tone + noise) * env
		var val16: int = int(clampf(val, -1.0, 1.0) * 32767.0)
		bytes.encode_s16(i * 2, val16)
		
	return _create_wav_stream(bytes, rate, false)

func _generate_arpeggio_wav(freqs: Array, note_duration: float, max_vol: float) -> AudioStreamWAV:
	var rate: int = 22050
	var samples_per_note: int = int(note_duration * rate)
	var total_samples: int = samples_per_note * freqs.size()
	var bytes: PackedByteArray = PackedByteArray()
	bytes.resize(total_samples * 2)
	
	var sample_idx: int = 0
	for f in freqs:
		var freq: float = float(f)
		var phase: float = 0.0
		for i in range(samples_per_note):
			var t: float = float(i) / float(samples_per_note)
			var env: float = (1.0 - t * 0.8) * max_vol
			phase += (freq * TAU) / rate
			var sample: float = (sin(phase) + sin(phase * 2.0) * 0.25) * env
			var val16: int = int(clampf(sample, -1.0, 1.0) * 32767.0)
			bytes.encode_s16(sample_idx * 2, val16)
			sample_idx += 1
			
	return _create_wav_stream(bytes, rate, false)

func _generate_sweep_wav(duration: float, start_freq: float, end_freq: float, max_vol: float) -> AudioStreamWAV:
	var rate: int = 22050
	var total_samples: int = int(duration * rate)
	var bytes: PackedByteArray = PackedByteArray()
	bytes.resize(total_samples * 2)
	
	var phase: float = 0.0
	for i in range(total_samples):
		var t: float = float(i) / float(total_samples)
		var freq: float = lerp(start_freq, end_freq, sqrt(t))
		var env: float = sin(t * PI) * max_vol
		phase += (freq * TAU) / rate
		var sample: float = sin(phase) * env
		var val16: int = int(clampf(sample, -1.0, 1.0) * 32767.0)
		bytes.encode_s16(i * 2, val16)
		
	return _create_wav_stream(bytes, rate, false)

func _generate_boost_wav() -> AudioStreamWAV:
	var rate: int = 22050
	var duration: float = 0.35
	var total_samples: int = int(duration * rate)
	var bytes: PackedByteArray = PackedByteArray()
	bytes.resize(total_samples * 2)
	
	var phase: float = 0.0
	for i in range(total_samples):
		var t: float = float(i) / float(total_samples)
		var freq: float = lerp(120.0, 340.0, t)
		phase += (freq * TAU) / rate
		var hum: float = sin(phase) * 0.4
		var rush: float = (randf() * 2.0 - 1.0) * 0.5
		var env: float = sin(t * PI) * 0.75
		var val16: int = int(clampf((hum + rush) * env, -1.0, 1.0) * 32767.0)
		bytes.encode_s16(i * 2, val16)
		
	return _create_wav_stream(bytes, rate, false)

func _generate_explosion_wav() -> AudioStreamWAV:
	var rate: int = 22050
	var duration: float = 0.55
	var total_samples: int = int(duration * rate)
	var bytes: PackedByteArray = PackedByteArray()
	bytes.resize(total_samples * 2)
	
	var phase: float = 0.0
	for i in range(total_samples):
		var t: float = float(i) / float(total_samples)
		var env: float = (1.0 - t) * (1.0 - t) * 0.95
		phase += (70.0 * (1.0 - t * 0.6) * TAU) / rate
		var boom: float = sin(phase) * 0.5
		var blast: float = (randf() * 2.0 - 1.0) * 0.7
		var val16: int = int(clampf((boom + blast) * env, -1.0, 1.0) * 32767.0)
		bytes.encode_s16(i * 2, val16)
		
	return _create_wav_stream(bytes, rate, false)

func _generate_fanfare_wav(is_victory: bool) -> AudioStreamWAV:
	var freqs: Array = [523.25, 659.25, 783.99, 1046.50] if is_victory else [440.0, 392.0, 349.23, 277.18]
	var durations: Array = [0.18, 0.18, 0.18, 0.55] if is_victory else [0.22, 0.22, 0.22, 0.60]
	var rate: int = 22050
	
	var total_samples: int = 0
	for d in durations:
		total_samples += int(float(d) * rate)
		
	var bytes: PackedByteArray = PackedByteArray()
	bytes.resize(total_samples * 2)
	
	var sample_idx: int = 0
	for n in range(freqs.size()):
		var f: float = freqs[n]
		var d_samples: int = int(float(durations[n]) * rate)
		var phase: float = 0.0
		for s in range(d_samples):
			var t: float = float(s) / float(d_samples)
			var env: float = (1.0 - t * 0.4) * 0.65
			phase += (f * TAU) / rate
			var sample: float = (sin(phase) + sin(phase * 2.0) * 0.3) * env
			var val16: int = int(clampf(sample, -1.0, 1.0) * 32767.0)
			bytes.encode_s16(sample_idx * 2, val16)
			sample_idx += 1
			
	return _create_wav_stream(bytes, rate, false)

func _generate_arcade_bgm() -> AudioStreamWAV:
	# 4-measure upbeat looping electronic chiptune bass and arpeggio groove (~130 BPM)
	var rate: int = 22050
	var bpm: float = 130.0
	var beat_sec: float = 60.0 / bpm
	var sixteenth_sec: float = beat_sec / 4.0
	var total_sixteenths: int = 64 # 4 bars of 16 steps = ~7.38 seconds seamless loop
	var total_samples: int = int(float(total_sixteenths) * sixteenth_sec * rate)
	
	var bytes: PackedByteArray = PackedByteArray()
	bytes.resize(total_samples * 2)
	
	# Bass root progression: C -> Ab -> Bb -> G
	var chord_roots: Array = [130.81, 103.83, 116.54, 98.0] # C3, Ab2, Bb2, G2
	# Melodic arpeggio pattern offsets (semi-tones)
	var arp_pattern: Array = [0, 7, 12, 15, 12, 7, 0, 12]
	
	var samples_per_step: int = int(sixteenth_sec * rate)
	
	var bass_phase: float = 0.0
	var lead_phase: float = 0.0
	
	for step in range(total_sixteenths):
		var bar_idx: int = (step / 16) % 4
		var root_freq: float = chord_roots[bar_idx]
		
		# Lead note calculation
		var arp_offset: int = arp_pattern[step % 8]
		var lead_freq: float = root_freq * pow(2.0, (12.0 + arp_offset) / 12.0)
		
		for s in range(samples_per_step):
			var idx: int = step * samples_per_step + s
			if idx >= total_samples:
				break
			var step_t: float = float(s) / float(samples_per_step)
			
			# Bass synth (square/saw)
			bass_phase += (root_freq * TAU) / rate
			var bass_sample: float = (1.0 if sin(bass_phase) >= 0.0 else -1.0) * 0.28 * (1.0 - step_t * 0.5)
			
			# Lead arpeggio (sine + pulse)
			lead_phase += (lead_freq * TAU) / rate
			var lead_sample: float = sin(lead_phase) * 0.22 * (1.0 - step_t * 0.8)
			
			# Soft kick / hi-hat on every quarter beat
			var drum_sample: float = 0.0
			if step % 4 == 0:
				# Kick thump
				var kick_t: float = float(s) / float(samples_per_step)
				drum_sample += sin(step_t * 60.0) * (1.0 - kick_t) * 0.35
			elif step % 2 == 1:
				# Hat noise tick
				drum_sample += (randf() * 2.0 - 1.0) * (1.0 - step_t) * 0.12
				
			var mix: float = bass_sample + lead_sample + drum_sample
			var val16: int = int(clampf(mix * 0.8, -1.0, 1.0) * 32767.0)
			bytes.encode_s16(idx * 2, val16)
			
	return _create_wav_stream(bytes, rate, true)
