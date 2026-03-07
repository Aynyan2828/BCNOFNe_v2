#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
g~y]~;S]~|g~xa0g~x]~e]~|]~k
SSD/HDD;Nqd`!NASq[0
"""

import os
import shutil
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import json


class StorageManager:
    """g~y]~;S]~|g~xa0Q0]~ig~y"""
    
    def __init__(
        self,
        ssd_path: str = "/home/pi/autonomous_ai",
        hdd_path: str = "/mnt/hdd/archive",
        access_threshold_days: int = 30,
        config_file: str = "/home/pi/autonomous_ai/storage_config.json"
    ):
        """
        Df`0
        
        Args:
            ssd_path: SSD:~n]~N[0
            hdd_path: HDD:~n]~N[0
            access_threshold_days: [jg~bg~og~{g~yLe(p:~n~߆d
            config_file: mX0g~ag~d]~k:~n]~N[0
        """
        self.ssd_path = Path(ssd_path)
        self.hdd_path = Path(hdd_path)
        self.access_threshold_days = access_threshold_days
        self.config_file = Path(config_file)
        
        # ]~0E0]~lg~o]~;Sa0
        self.ssd_path.mkdir(parents=True, exist_ok=True)
        self.hdd_path.mkdir(parents=True, exist_ok=True)
        
        # m
Yjm:~|:~
        self.config = self._load_config()
    
    def _load_config(self) -> Dict:
        """mX0g~ag~d]~kg~[jm:~|:~"""
        if self.config_file.exists():
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        # ]~00g~i]~k]~hm0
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
        """mX0g~ag~d]~kg~CROfm0""
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
    
    def get_disk_usage(self, path: str) -> Dict:
        """
        ]~0E0g~yg~ohe
NR?~0
        
        Args:
            path: ]~"I0]~0Q0:~6TK]~N[0
            
        Returns:
            heWN0cq:~n
j]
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
            print(f"]~0E0g~yg~oheNSRJ0]~i]~|: {e}")
            return {}
    
    def find_old_files(self, days: int = None) -> List[Path]:
        """
        ?d:~00g~ag~d]~kg~HTdatb
        
        Args:
            days: [jg~bg~og~{g~yLe(p0W kX :~j:~0t7;S0mXdg~CR}h00
            
        Returns:
            ?d:~00g~ag~d]~k:~n]~jg~y]~0
        """
        if days is None:
            days = self.access_threshold_days
        
        threshold_time = datetime.now() - timedelta(days=days)
        old_files = []
        
        try:
            for file_path in self.ssd_path.rglob("*"):
                # ]~0E0]~lg~o]~;S:~og~yg~m]~00
                if not file_path.is_file():
                    continue
                
                # d`0g~]~|]~s]~"I0]~0Q0
                if self._should_exclude(file_path):
                    continue
                
                # g~bg~og~{g~yN0O]~"I0]~0Q0
                atime = datetime.fromtimestamp(file_path.stat().st_atime)
                if atime < threshold_time:
                    old_files.append(file_path)
            
            return old_files
            
        except Exception as e:
            print(f"?d:~00g~ag~d]~katbg~h]~i]~|: {e}")
            return []
    
    def _should_exclude(self, file_path: Path) -> bool:
        """
        ]~C0g~d]~kg~^R`&:~y:~*]~"I0]~0Q0
        
        Args:
            file_path: ]~C0g~d]~k]~N[0
            
        Returns:
            d`&:~y:~*!g~krue
        """
        for pattern in self.config.get("exclude_patterns", []):
            if file_path.match(pattern):
                return True
        return False
    
    def move_to_hdd(self, file_path: Path) -> bool:
        """
        ]~C0g~d]~kg~DD:~kX{0
        
        Args:
            file_path: X{&g~]N0g~ag~d]~k
            
        Returns:
            N|:~R%g~krue
        """
        try:
            # 6xǇ~]~N[0g~[hn0
            relative_path = file_path.relative_to(self.ssd_path)
            
            # HDDs0OfmO0
            hdd_file_path = self.hdd_path / relative_path
            
            # ]~0E0]~lg~o]~;Sa0
            hdd_file_path.parent.mkdir(parents=True, exist_ok=True)
            
            # ]~C0g~d]~kX{0
            shutil.move(str(file_path), str(hdd_file_path))
            
            # g~w]~s]~a]~0Q0]~j]~sg~oa00;SL0]~RY0]~g]~s00
            # file_path.symlink_to(hdd_file_path)
            
            print(f"X{Rn_z0 {file_path} -> {hdd_file_path}")
            return True
            
        except Exception as e:
            print(f"]~C0g~d]~kX{J0]~i]~|: {e}")
            return False
    
    def archive_old_files(self, dry_run: bool = False) -> Dict:
        """
        ?d:~00g~ag~d]~kg~DD:~kg~b]~|g~kg~d]~0
        
        Args:
            dry_run: nW:~k:~oX{%:~X!Rz*0:~
            
        Returns:
            najuHQh:~n
j]
        """
        old_files = self.find_old_files()
        
        result = {
            "total_files": len(old_files),
            "moved_files": 0,
            "failed_files": 0,
            "total_size": 0,
            "dry_run": dry_run,
            "moved_details": []  # 700g~ag~d]~k:~nsrc/dst/size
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
                    print(f"[DRY RUN] X{BzzNn0 {file_path} ({file_size} bytes)")
                    result["moved_files"] += 1
                    result["moved_details"].append({
                        "src": str(file_path),
                        "dst": "(dry-run)",
                        "size": file_size
                    })
                    
            except Exception as e:
                print(f"]~C0g~d]~kf0J0]~i]~|: {e}")
                result["failed_files"] += 1
        
        return result
    
    def setup_nas(self, share_name: str = "autonomous_ai") -> bool:
        """
        NASq[\Rm2Y|0amba00
        
        Args:
            share_name: q[Yr
            
        Returns:
            N|:~R%g~krue
        """
        try:
            # Samba:~_F0]~sg~y]~;S0]~k:~L:~f:~0K:~rbz0
            result = subprocess.run(
                ["which", "smbd"],
                capture_output=True,
                text=True
            )
            
            if result.returncode != 0:
                print("g~h]~i]~|: Samba:~_F0]~sg~y]~;S0]~k:~L:~f:~0*":~^S")
                print("g~d]~sg~y]~;S0]~k: sudo apt-get install samba")
                return False
            
            # SambamX0g~ag~d]~k:~k}0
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
            
            print("es]N0mXR /etc/samba/smb.conf :~k}	:~R; :~
N%:~:")
            print(samba_config)
            print("\nmX~_="{es]N0g~s]~i]~\Rna_ :~f:~
N%:~:")
            print("sudo systemctl restart smbd")
            print("sudo smbpasswd -a pi")
            
            return True
            
        except Exception as e:
            print(f"NASmXJ0]~i]~|: {e}")
            return False
    
    def get_storage_summary(self) -> str:
        """
        g~y]~;S]~|g~x:~n+"t0R?~0
        
        Returns:
            +"t0gć`0
        """
        ssd_usage = self.get_disk_usage(str(self.ssd_path))
        hdd_usage = self.get_disk_usage(str(self.hdd_path))
        
        summary = "# g~y]~;S]~|g~xg~u]~i]~|\n\n"
        
        summary += "## SSDheASn"
        if ssd_usage:
            summary += f"- 7h0 {ssd_usage['total'] / (1024**3):.2f} GB\n"
            summary += f"- h: {ssd_usage['used'] / (1024**3):.2f} GB\n"
            summary += f"- hz:~0 {ssd_usage['free'] / (1024**3):.2f} GB\n"
            summary += f"- h0 {ssd_usage['percent']:.1f}%\n"
        
        summary += "\n## HDDheASn"
        if hdd_usage:
            summary += f"- 7h0 {hdd_usage['total'] / (1024**3):.2f} GB\n"
            summary += f"- h: {hdd_usage['used'] / (1024**3):.2f} GB\n"
            summary += f"- hz:~0 {hdd_usage['free'] / (1024**3):.2f} GB\n"
            summary += f"- h0 {hdd_usage['percent']:.1f}%\n"
        
        # ?d:~00g~ag~d]~k(p
        old_files = self.find_old_files()
        summary += f"\n## g~b]~|g~kg~d]~uTcL_n"
        summary += f"- {self.access_threshold_days}Lees`g~bg~og~{g~y: {len(old_files)}]~C0g~d]~k\n"
        
        return summary
    
    def cleanup_temp_files(self) -> int:
        """
        sN00g~ag~d]~kg~pd
        
        Returns:
            OR:~R%]~C0g~d]~k(p
        """
        deleted_count = 0
        temp_patterns = ["*.tmp", "*.temp", "*.cache"]
        
        try:
            for pattern in temp_patterns:
                for file_path in self.ssd_path.rglob(pattern):
                    if file_path.is_file():
                        file_path.unlink()
                        deleted_count += 1
                        print(f"OR: {file_path}")
            
            return deleted_count
            
        except Exception as e:
            print(f"sN00g~ag~d]~kORg~h]~i]~|: {e}")
            return deleted_count
    
    def monitor_storage(self, threshold_percent: float = 80.0) -> Optional[Dict]:
        """
        g~y]~;S]~|g~xg~$Xn\` 2~0f߆dg~[v04":~nIf;0
        
        Args:
            threshold_percent: f;Of߆d0;S0]~|g~{]~s]~(|0
            
        Returns:
            f;0cq0Nd_!:~NL:~pNone00
        """
        ssd_usage = self.get_disk_usage(str(self.ssd_path))
        
        if ssd_usage and ssd_usage["percent"] > threshold_percent:
            return {
                "level": "warning",
                "message": f"SSDh02 {ssd_usage['percent']:.1f}%:~kUe :~~:~R%",
                "usage": ssd_usage,
                "recommendation": "?d:~00g~ag~d]~k:~ng~b]~|g~kg~d]~`Rna_ :~f:~
N%:~"
            }
        
        return None


# ]~0[0]~Qu
if __name__ == "__main__":
    storage = StorageManager(
        ssd_path="/tmp/test_ssd",
        hdd_path="/tmp/test_hdd"
    )
    
    print("=== g~y]~;S]~|g~xg~u]~i]~| ===")
    print(storage.get_storage_summary())
    
    print("\n=== ?d:~00g~ag~d]~katb ===")
    old_files = storage.find_old_files(days=7)
    print(f"]N%:~]N%:~n0g~ag~d]~k: {len(old_files)}߆0)
    
    print("\n=== g~b]~|g~kg~d]~nnaɛ|;S0]~ig~d]~i]~s00===")
    result = storage.archive_old_files(dry_run=True)
    print(f"Ǉ~Ζa]~C0g~d]~k: {result['total_files']}߆0)
    print(f"7h;SW0g~dg~z: {result['total_size'] / (1024**2):.2f} MB")
    
    print("\n=== g~y]~;S]~|g~x6c0===")
    alert = storage.monitor_storage(threshold_percent=50.0)
    if alert:
        print(f"f;0 {alert['message']}")
    else:
        print("`Wa_!:~0)
