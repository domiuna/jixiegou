import numpy as np
import noisereduce as nr
import librosa

class FanNoiseFilter:
    def __init__(self,sample_rate=16000, noise_file="/home/pi/fannoise.wav", gain_db=1):
        """
        初始化风扇噪声过滤器
        
        参数:
            sample_rate (int): 音频采样率，默认16000Hz
            noise_file (str): 风扇噪声样本文件路径
        """
        self.sample_rate = sample_rate
        self.fan_noise_profile = self._load_noise_profile(noise_file)
        self.gain_db = gain_db
        
    def _load_noise_profile(self, noise_file_path):
        """
        从WAV文件加载噪声配置文件
        
        参数:
            noise_file_path (str): 噪声文件路径
            
        返回:
            numpy.ndarray: 噪声配置文件
        """
        try:
            # 使用librosa加载音频文件，自动重采样到目标采样率
            noise_audio, sr = librosa.load(noise_file_path, sr=self.sample_rate)
            print(f"load: {noise_file_path}, sample rate: {sr}")
            return noise_audio
        except Exception as e:
            print(f"load file fail: {e}")
            return None
        
    def _apply_gain(self, audio_data):
        """
        应用增益到音频数据
        
        参数:
            audio_data (bytes): 音频数据（PCM 16位）
            
        返回:
            bytes: 增益后的音频数据
        """
        if self.gain_db == 0:
            return audio_data
        
        try:
            # 将二进制数据转换为numpy数组
            audio_frame = np.frombuffer(audio_data, dtype=np.int16)
            
            # 转换为浮点数
            audio_float = audio_frame.astype(np.float32) / 32768.0
            
            # 计算增益因子
            gain_factor = 10 ** (self.gain_db / 20.0)
            
            # 应用增益
            amplified_audio = audio_float * gain_factor
            
            # 限制幅值在[-1, 1]范围内，防止削波
            amplified_audio = np.clip(amplified_audio, -1.0, 1.0)
            
            # 转换回整数
            amplified_frame = (amplified_audio * 32768.0).astype(np.int16)
            return amplified_frame.tobytes()
            
        except Exception as e:
            print(f"增益处理错误: {e}")
            return audio_data
        
    def filter_fan_noise(self, audio_data):
        """
        过滤风扇噪声接口
        
        参数:
            audio_data (bytes): 原始音频数据（PCM 16位）
            
        返回:
            bytes: 降噪后的音频数据（PCM 16位）
        """
        if self.fan_noise_profile is None:
            return audio_data
        
        try:
            # 将二进制数据转换为numpy数组
            audio_frame = np.frombuffer(audio_data, dtype=np.int16)
            
            # 转换为浮点数
            audio_float = audio_frame.astype(np.float32) / 32768.0
            
            # 应用噪声减少
            reduced_noise = nr.reduce_noise(
                y=audio_float, 
                sr=self.sample_rate, 
                y_noise=self.fan_noise_profile,
                prop_decrease=1.0,  # 减少100%的噪声
                stationary=True  # 假设噪声是平稳的（如风扇声）
            )
            
            # 转换回整数并返回二进制数据
            denoised_frame = (reduced_noise * 32768.0).astype(np.int16)
            
            denoised_data = denoised_frame.tobytes()
            # 应用增益
            amplified_data = self._apply_gain(denoised_data)
            
            return amplified_data
            
        except Exception as e:
            print(f"降噪处理错误: {e}")
            return audio_data