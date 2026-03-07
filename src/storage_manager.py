��#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
g~y�]~;S�]~|�g~x���a���0�g~x�]~e�]~|�]~k�
SSD/HDD�;Nq�d����`�!NAS�q�[��0
"""

import os
import shutil
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import json


class StorageManager:
    """g~y�]~;S�]~|�g~x���a���0Q0]~i�g~y�"""
    
    def __init__(
        self,
        ssd_path: str = "/home/pi/autonomous_ai",
        hdd_path: str = "/mnt/hdd/archive",
        access_threshold_days: int = 30,
        config_file: str = "/home/pi/autonomous_ai/storage_config.json"
    ):
        """
        ��Df�`���0
        
        Args:
            ssd_path: SSD:~n�]~�N[0
            hdd_path: HDD:~n�]~�N[0
            access_threshold_days: [�j�g~b�g~o�g~{�g~y�L�e�(�p�:~n��~�߆d�
            config_file: ��m����X�0g~a�g~d�]~k�:~n�]~�N[0
        """
        self.ssd_path = Path(ssd_path)
        self.hdd_path = Path(hdd_path)
        self.access_threshold_days = access_threshold_days
        self.config_file = Path(config_file)
        
        # ]~�0E0]~l�g~o�]~;S���a�0
        self.ssd_path.mkdir(parents=True, exist_ok=True)
        self.hdd_path.mkdir(parents=True, exist_ok=True)
        
        # ��m���
Yj�m�:~��|�:~�
        self.config = self._load_config()
    
    def _load_config(self) -> Dict:
        """��m����X�0g~a�g~d�]~k�g~�[j�m�:~��|�:~�"""
        if self.config_file.exists():
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # ]~�0�0g~i�]~k�]~��h�m����0
        return {
            "exclude_patterns": [
                "*.log",
                "*.tmp",
                ".git/*",
                "__pycache__/*"
            ],
            "archive_extensions": [
                ".zip", ".tar", ".gz", ".bz2", ".7z"
            ],
            "large_file_threshold_mb": 100
        }
    
    def _save_config(self):
        """��m����X�0g~a�g~d�]~k�g~CR�Ofm��0""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
    
    def get_disk_usage(self, path: str) -> Dict:
        """
        ]~�0E0g~y�g~o����h�e�
NR�?���~��0
        
        Args:
            path: ]~"I0]~�0Q0:~6TK�]~�N[0
            
        Returns:
            ���h�e�WN�0c�q�:~n��
j�]
        """
        try:
            stat = shutil.disk_usage(path)
            return {
                "total": stat.total,
                "used": stat.used,
                "free": stat.free,
                "percent": (stat.used / stat.total) * 100 if stat.total > 0 else 0
            }
        except Exception as e:
            print(f"]~�0E0g~y�g~o����h�e�N�S��RJ0]~i�]~|�: {e}")
            return {}
    
    def find_old_files(self, days: int = None) -> List[Path]:
        """
        ?�d�:~�0�0g~a�g~d�]~k�g~HTd��at�b�
        
        Args:
            days: [�j�g~b�g~o�g~{�g~y�L�e�(�p��0�W k���X �:~j�:~�0��t�7�;S�0��m����X�d�g~CR}���h��0�0
            
        Returns:
            ?�d�:~�0�0g~a�g~d�]~k�:~n�]~j�g~y�]~�0
        """
        if days is None:
            days = self.access_threshold_days
        
        threshold_time = datetime.now() - timedelta(days=days)
        old_files = []
        
        try:
            for file_path in self.ssd_path.rglob("*"):
                # ]~�0E0]~l�g~o�]~;S�:~o�g~y�g~m�]~�0�0
                if not file_path.is_file():
                    continue
                
                # �d����`�0g~�]~|�]~s�]~"I0]~�0Q0
                if self._should_exclude(file_path):
                    continue
                
                # g~b�g~o�g~{�g~y�N��0�O]~"I0]~�0Q0
                atime = datetime.fromtimestamp(file_path.stat().st_atime)
                if atime < threshold_time:
                    old_files.append(file_path)
            
            return old_files
            
        except Exception as e:
            print(f"?�d�:~�0�0g~a�g~d�]~k����at�b�g~h�]~i�]~|�: {e}")
            return []
    
    def _should_exclude(self, file_path: Path) -> bool:
        """
        ]~�C0g~d�]~k�g~^�R���`&:~y�:~*��]~"I0]~�0Q0
        
        Args:
            file_path: ]~�C0g~d�]~k�]~�N[0
            
        Returns:
            �d����`&:~y�:~*��!g~krue
        """
        for pattern in self.config.get("exclude_patterns", []):
            if file_path.match(pattern):
                return True
        return False
    
    def move_to_hdd(self, file_path: Path) -> bool:
        """
        ]~�C0g~d�]~k�g~��DD:~k�X�{���0
        
        Args:
            file_path: X�{���&g~]N�0g~a�g~d�]~k�
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        try:
            # 6�x�Ǉ~�]~�N[0g~�[h���n��0
            relative_path = file_path.relative_to(self.ssd_path)
            
            # HDDs���0�Ofm�O�0
            hdd_file_path = self.hdd_path / relative_path
            
            # ]~�0E0]~l�g~o�]~;S���a�0
            hdd_file_path.parent.mkdir(parents=True, exist_ok=True)
            
            # ]~�C0g~d�]~k�X�{���0
            shutil.move(str(file_path), str(hdd_file_path))
            
            # g~w�]~s�]~�a�]~�0Q0]~j�]~s�g~o���a�0�0;SL0]~�RY0]~g�]~s��0�0
            # file_path.symlink_to(hdd_file_path)
            
            print(f"X�{���Rn��_z��0 {file_path} -> {hdd_file_path}")
            return True
            
        except Exception as e:
            print(f"]~�C0g~d�]~k�X�{���J0]~i�]~|�: {e}")
            return False
    
    def archive_old_files(self, dry_run: bool = False) -> Dict:
        """
        ?�d�:~�0�0g~a�g~d�]~k�g~��DD:~k�g~b�]~|�g~k�g~d�]~�0
        
        Args:
            dry_run: ���nW:~k�:~o�X�{����%:~�X�!R�z���*��0:~�
            
        Returns:
            ���na��ju�HQ�h:~n��
j�]
        """
        old_files = self.find_old_files()
        
        result = {
            "total_files": len(old_files),
            "moved_files": 0,
            "failed_files": 0,
            "total_size": 0,
            "dry_run": dry_run,
            "moved_details": []  # 7��0�0g~a�g~d�]~k�:~n�src/dst/size
        }
        
        for file_path in old_files:
            try:
                file_size = file_path.stat().st_size
                result["total_size"] += file_size
                
                if not dry_run:
                    relative_path = file_path.relative_to(self.ssd_path)
                    hdd_dest = self.hdd_path / relative_path
                    if self.move_to_hdd(file_path):
                        result["moved_files"] += 1
                        result["moved_details"].append({
                            "src": str(file_path),
                            "dst": str(hdd_dest),
                            "size": file_size
                        })
                    else:
                        result["failed_files"] += 1
                else:
                    print(f"[DRY RUN] X�{��Bzz��Nn��0 {file_path} ({file_size} bytes)")
                    result["moved_files"] += 1
                    result["moved_details"].append({
                        "src": str(file_path),
                        "dst": "(dry-run)",
                        "size": file_size
                    })
                    
            except Exception as e:
                print(f"]~�C0g~d�]~k��f���0J0]~i�]~|�: {e}")
                result["failed_files"] += 1
        
        return result
    
    def setup_nas(self, share_name: str = "autonomous_ai") -> bool:
        """
        NAS�q�[��\R���m���2Y|��0amba�0�0
        
        Args:
            share_name: �q�[�Yr�
            
        Returns:
            ��N�|:~�R�%g~krue
        """
        try:
            # Samba:~�_F0]~s�g~y�]~;S�0]~k�:~�L�:~f�:~�0K�:~�rb�z����0
            result = subprocess.run(
                ["which", "smbd"],
                capture_output=True,
                text=True
            )
            
            if result.returncode != 0:
                print("g~h�]~i�]~|�: Samba:~�_F0]~s�g~y�]~;S�0]~k�:~�L�:~f�:~�0*":~^S�")
                print("g~d�]~s�g~y�]~;S�0]~k�: sudo apt-get install samba")
                return False
            
            # Samba��m����X�0g~a�g~d�]~k�:~k��}����0
            samba_config = f"""
[{share_name}]
    path = {self.hdd_path}
    browseable = yes
    read only = no
    guest ok = no
    valid users = pi
    create mask = 0644
    directory mask = 0755
"""
            
            print("��e�s�]N�0��m����XR� /etc/samba/smb.conf :~k��}�	���:~�R; :~
N�%:~��:")
            print(samba_config)
            print("\n��m����X~��_�="{�e�s�]N�0g~s�]~�i�]~�\R����na��_ �:~f�:~
N�%:~��:")
            print("sudo systemctl restart smbd")
            print("sudo smbpasswd -a pi")
            
            return True
            
        except Exception as e:
            print(f"NAS��m����XJ0]~i�]~|�: {e}")
            return False
    
    def get_storage_summary(self) -> str:
        """
        g~y�]~;S�]~|�g~x�:~n���+"t��0R�?���~��0
        
        Returns:
            ��+"t��0�gć`�0
        """
        ssd_usage = self.get_disk_usage(str(self.ssd_path))
        hdd_usage = self.get_disk_usage(str(self.hdd_path))
        
        summary = "# g~y�]~;S�]~|�g~x�g~u�]~�i�]~|�\n\n"
        
        summary += "## SSD���h�e�ASn"
        if ssd_usage:
            summary += f"- 7���h��0 {ssd_usage['total'] / (1024**3):.2f} GB\n"
            summary += f"- ���h�: {ssd_usage['used'] / (1024**3):.2f} GB\n"
            summary += f"- h�z�:~�0 {ssd_usage['free'] / (1024**3):.2f} GB\n"
            summary += f"- ���h����0 {ssd_usage['percent']:.1f}%\n"
        
        summary += "\n## HDD���h�e�ASn"
        if hdd_usage:
            summary += f"- 7���h��0 {hdd_usage['total'] / (1024**3):.2f} GB\n"
            summary += f"- ���h�: {hdd_usage['used'] / (1024**3):.2f} GB\n"
            summary += f"- h�z�:~�0 {hdd_usage['free'] / (1024**3):.2f} GB\n"
            summary += f"- ���h����0 {hdd_usage['percent']:.1f}%\n"
        
        # ?�d�:~�0�0g~a�g~d�]~k�(�p�
        old_files = self.find_old_files()
        summary += f"\n## g~b�]~|�g~k�g~d�]~���uTc�L_n"
        summary += f"- {self.access_threshold_days}L�e���e�s���`g~b�g~o�g~{�g~y�: {len(old_files)}]~�C0g~d�]~k�\n"
        
        return summary
    
    def cleanup_temp_files(self) -> int:
        """
        s��N��0�0g~a�g~d�]~k�g~���p�d�
        
        Returns:
            �O�R:~�R�%]~�C0g~d�]~k�(�p�
        """
        deleted_count = 0
        temp_patterns = ["*.tmp", "*.temp", "*.cache"]
        
        try:
            for pattern in temp_patterns:
                for file_path in self.ssd_path.rglob(pattern):
                    if file_path.is_file():
                        file_path.unlink()
                        deleted_count += 1
                        print(f"�O�R: {file_path}")
            
            return deleted_count
            
        except Exception as e:
            print(f"s��N��0�0g~a�g~d�]~k��O�Rg~h�]~i�]~|�: {e}")
            return deleted_count
    
    def monitor_storage(self, threshold_percent: float = 80.0) -> Optional[Dict]:
        """
        g~y�]~;S�]~|�g~x�g~$Xn\���` �2~�0f߆d�g~�[v��04":~�nI���f�;��0
        
        Args:
            threshold_percent: ��f�;�Of߆d��0;S�0]~|�g~{�]~s�]~(�|��0
            
        Returns:
            ��f�;���0c�q��0�N�d��_�!:~�NL�:~p�None�0�0
        """
        ssd_usage = self.get_disk_usage(str(self.ssd_path))
        
        if ssd_usage and ssd_usage["percent"] > threshold_percent:
            return {
                "level": "warning",
                "message": f"SSD���h����02 {ssd_usage['percent']:.1f}%:~k�U��e �:~~�:~�R�%",
                "usage": ssd_usage,
                "recommendation": "?�d�:~�0�0g~a�g~d�]~k�:~n�g~b�]~|�g~k�g~d�]~�`R����na��_ �:~f�:~
N�%:~��"
            }
        
        return None


# ]~�0[0]~��Qu
if __name__ == "__main__":
    storage = StorageManager(
        ssd_path="/tmp/test_ssd",
        hdd_path="/tmp/test_hdd"
    )
    
    print("=== g~y�]~;S�]~|�g~x�g~u�]~�i�]~|� ===")
    print(storage.get_storage_summary())
    
    print("\n=== ?�d�:~�0�0g~a�g~d�]~k����at�b� ===")
    old_files = storage.find_old_files(days=7)
    print(f"��]N�%:~]N�%:~�n�0g~a�g~d�]~k�: {len(old_files)}߆�0)
    
    print("\n=== g~b�]~|�g~k�g~d�]~��n��na�ɛ|�;S�0]~i�g~d�]~i�]~s��0�0===")
    result = storage.archive_old_files(dry_run=True)
    print(f"Ǉ~�Ζa�]~�C0g~d�]~k�: {result['total_files']}߆�0)
    print(f"7���h�;SW0g~d�g~z�: {result['total_size'] / (1024**2):.2f} MB")
    
    print("\n=== g~y�]~;S�]~|�g~x�6�c����0===")
    alert = storage.monitor_storage(threshold_percent=50.0)
    if alert:
        print(f"��f�;��0 {alert['message']}")
    else:
        print("`��Wa��_�!:~�0)
