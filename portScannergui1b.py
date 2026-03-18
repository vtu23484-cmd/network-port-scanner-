import socket
import threading
import time
import queue
import sys
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from dataclasses import dataclass
from typing import List, Tuple, Optional
import ipaddress

# ---------------------------
# Enhanced Service Map
# ---------------------------
COMMON_PORTS = {
    20: 'FTP-data', 21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP', 
    53: 'DNS', 67: 'DHCP', 68: 'DHCP', 69: 'TFTP', 80: 'HTTP', 
    110: 'POP3', 123: 'NTP', 135: 'RPC', 137: 'NetBIOS', 138: 'NetBIOS', 
    139: 'NetBIOS', 143: 'IMAP', 161: 'SNMP', 162: 'SNMP-trap', 194: 'IRC',
    389: 'LDAP', 443: 'HTTPS', 445: 'SMB', 465: 'SMTPS', 514: 'Syslog',
    515: 'LPD', 520: 'RIP', 521: 'RIPng', 525: 'Timed', 530: 'RPC',
    531: 'IRC', 532: 'Netnews', 533: 'Netwall', 540: 'UUCP', 542: 'Commerce',
    543: 'Kerberos', 544: 'Kerberos', 545: 'Kerberos', 546: 'DHCPv6',
    547: 'DHCPv6', 548: 'AFP', 549: 'IDFP', 550: 'new-rwho', 554: 'RTSP',
    556: 'Remotefs', 560: 'rmonitor', 561: 'monitor', 563: 'NNTP-over-TLS',
    564: '9P', 565: 'whoami', 566: 'streettalk', 567: 'banyan-rpc',
    568: 'banyan-rpc', 569: 'banyan-rpc', 570: 'demon', 571: 'udemon',
    572: 'sonar', 573: 'banyan-rpc', 574: 'banyan-rpc', 575: 'banyan-rpc',
    576: 'banyan-rpc', 577: 'banyan-rpc', 578: 'banyan-rpc', 579: 'banyan-rpc',
    580: 'banyan-rpc', 581: 'banyan-rpc', 582: 'banyan-rpc', 583: 'banyan-rpc',
    584: 'banyan-rpc', 585: 'banyan-rpc', 586: 'banyan-rpc', 587: 'SMTP Submission',
    588: 'banyan-rpc', 589: 'banyan-rpc', 590: 'banyan-rpc', 591: 'banyan-rpc',
    592: 'banyan-rpc', 593: 'banyan-rpc', 594: 'banyan-rpc', 595: 'banyan-rpc',
    596: 'banyan-rpc', 597: 'banyan-rpc', 598: 'banyan-rpc', 599: 'banyan-rpc',
    600: 'Sun IPC', 601: 'Sun IPC', 602: 'Sun IPC', 603: 'Sun IPC',
    604: 'Sun IPC', 605: 'Sun IPC', 606: 'Sun IPC', 607: 'Sun IPC',
    608: 'Sun IPC', 609: 'Sun IPC', 610: 'Sun IPC', 611: 'Sun IPC',
    612: 'Sun IPC', 613: 'Sun IPC', 614: 'Sun IPC', 615: 'Sun IPC',
    616: 'Sun IPC', 617: 'Sun IPC', 618: 'Sun IPC', 619: 'Sun IPC',
    620: 'Sun IPC', 621: 'Sun IPC', 622: 'Sun IPC', 623: 'Sun IPC',
    624: 'Sun IPC', 625: 'Sun IPC', 626: 'Sun IPC', 627: 'Sun IPC',
    628: 'Sun IPC', 629: 'Sun IPC', 630: 'Sun IPC', 631: 'IPP',
    632: 'bmpp', 633: 'bmpp', 634: 'bmpp', 635: 'bmpp',
    636: 'LDAPS', 637: 'bmpp', 638: 'bmpp', 639: 'bmpp',
    640: 'bmpp', 641: 'bmpp', 642: 'bmpp', 643: 'bmpp',
    644: 'bmpp', 645: 'bmpp', 646: 'bmpp', 647: 'bmpp',
    648: 'bmpp', 649: 'bmpp', 650: 'bmpp', 651: 'bmpp',
    652: 'bmpp', 653: 'bmpp', 654: 'bmpp', 655: 'bmpp',
    656: 'bmpp', 657: 'bmpp', 658: 'bmpp', 659: 'bmpp',
    660: 'Mac OS X Server', 661: 'bmpp', 662: 'bmpp', 663: 'bmpp',
    664: 'bmpp', 665: 'bmpp', 666: 'Doom', 667: 'bmpp',
    668: 'bmpp', 669: 'bmpp', 670: 'bmpp', 671: 'bmpp',
    872: 'Rsync', 873: 'Rsync', 888: 'CDDBP', 902: 'VMware',
    903: 'VMware', 904: 'VMware', 905: 'VMware', 906: 'VMware',
    907: 'VMware', 908: 'VMware', 909: 'VMware', 910: 'VMware',
    911: 'VMware', 912: 'VMware', 913: 'VMware', 914: 'VMware',
    915: 'VMware', 916: 'VMware', 917: 'VMware', 918: 'VMware',
    919: 'VMware', 920: 'VMware', 921: 'VMware', 922: 'VMware',
    923: 'VMware', 924: 'VMware', 925: 'VMware', 926: 'VMware',
    927: 'VMware', 928: 'VMware', 929: 'VMware', 930: 'VMware',
    931: 'VMware', 932: 'VMware', 933: 'VMware', 934: 'VMware',
    935: 'VMware', 936: 'VMware', 937: 'VMware', 938: 'VMware',
    939: 'VMware', 940: 'VMware', 941: 'VMware', 942: 'VMware',
    943: 'VMware', 944: 'VMware', 945: 'VMware', 946: 'VMware',
    947: 'VMware', 948: 'VMware', 949: 'VMware', 950: 'VMware',
    951: 'VMware', 952: 'VMware', 953: 'VMware', 954: 'VMware',
    955: 'VMware', 956: 'VMware', 957: 'VMware', 958: 'VMware',
    959: 'VMware', 960: 'VMware', 961: 'VMware', 962: 'VMware',
    963: 'VMware', 964: 'VMware', 965: 'VMware', 966: 'VMware',
    967: 'VMware', 968: 'VMware', 969: 'VMware', 970: 'VMware',
    971: 'VMware', 972: 'VMware', 973: 'VMware', 974: 'VMware',
    975: 'VMware', 976: 'VMware', 977: 'VMware', 978: 'VMware',
    979: 'VMware', 980: 'VMware', 981: 'VMware', 982: 'VMware',
    983: 'VMware', 984: 'VMware', 985: 'VMware', 986: 'VMware',
    987: 'VMware', 988: 'VMware', 989: 'FTP over TLS', 990: 'FTP over TLS',
    991: 'Netnews', 992: 'Telnet over TLS', 993: 'IMAPS', 994: 'IRC over TLS',
    995: 'POP3S', 996: 'vsinet', 997: 'maitrd', 998: 'puparp', 
    999: 'applix', 1000: 'cadlock', 1001: 'webpush', 1002: 'webpush',
    1003: 'webpush', 1004: 'webpush', 1005: 'webpush', 1006: 'webpush',
    1007: 'webpush', 1008: 'webpush', 1009: 'webpush', 1010: 'webpush',
    1011: 'webpush', 1012: 'webpush', 1013: 'webpush', 1014: 'webpush',
    1015: 'webpush', 1016: 'webpush', 1017: 'webpush', 1018: 'webpush',
    1019: 'webpush', 1020: 'webpush', 1021: 'webpush', 1022: 'webpush',
    1023: 'webpush', 1024: 'Reserved',
    1080: 'SOCKS', 1086: 'Star Wars', 1099: 'RMI Registry', 1100: 'Ming',
    1101: 'Ming', 1102: 'Ming', 1103: 'Ming', 1104: 'Ming',
    1105: 'Ming', 1106: 'Ming', 1107: 'Ming', 1108: 'Ming',
    1109: 'Ming', 1110: 'Ming', 1111: 'Ming', 1112: 'Ming',
    1113: 'Ming', 1114: 'Ming', 1115: 'Ming', 1116: 'Ming',
    1117: 'Ming', 1118: 'Ming', 1119: 'Ming', 1120: 'Ming',
    1121: 'Ming', 1122: 'Ming', 1123: 'Ming', 1124: 'Ming',
    1125: 'Ming', 1126: 'Ming', 1127: 'Ming', 1128: 'Ming',
    1129: 'Ming', 1130: 'Ming', 1131: 'Ming', 1132: 'Ming',
    1133: 'Ming', 1134: 'Ming', 1135: 'Ming', 1136: 'Ming',
    1137: 'Ming', 1138: 'Ming', 1139: 'Ming', 1140: 'Ming',
    1141: 'Ming', 1142: 'Ming', 1143: 'Ming', 1144: 'Ming',
    1145: 'Ming', 1146: 'Ming', 1147: 'Ming', 1148: 'Ming',
    1149: 'Ming', 1150: 'Ming',
    1433: 'MSSQL', 1434: 'MSSQL Browser', 1521: 'Oracle', 1701: 'L2TP',
    1723: 'PPTP', 3306: 'MySQL', 3389: 'RDP', 5432: 'PostgreSQL',
    5800: 'VNC', 5801: 'VNC-1', 5802: 'VNC-2', 5803: 'VNC-3',
    5900: 'VNC', 5901: 'VNC-1', 5902: 'VNC-2', 5903: 'VNC-3',
    5904: 'VNC-4', 5905: 'VNC-5', 5906: 'VNC-6', 5907: 'VNC-7',
    5908: 'VNC-8', 5909: 'VNC-9', 5910: 'VNC-10', 5911: 'VNC-11',
    5912: 'VNC-12', 5913: 'VNC-13', 5914: 'VNC-14', 5915: 'VNC-15',
    5916: 'VNC-16', 5917: 'VNC-17', 5918: 'VNC-18', 5919: 'VNC-19',
    5920: 'VNC-20', 5921: 'VNC-21', 5922: 'VNC-22', 5923: 'VNC-23',
    5924: 'VNC-24', 5925: 'VNC-25', 5926: 'VNC-26', 5927: 'VNC-27',
    5928: 'VNC-28', 5929: 'VNC-29', 5930: 'VNC-30', 5931: 'VNC-31',
    5932: 'VNC-32', 5933: 'VNC-33', 5934: 'VNC-34', 5935: 'VNC-35',
    5936: 'VNC-36', 5937: 'VNC-37', 5938: 'VNC-38', 5939: 'VNC-39',
    5940: 'VNC-40', 6000: 'X11', 6001: 'X11:1', 6002: 'X11:2',
    6003: 'X11:3', 6004: 'X11:4', 6005: 'X11:5', 6006: 'X11:6',
    6007: 'X11:7', 6008: 'X11:8', 6009: 'X11:9', 6010: 'X11:10',
    6379: 'Redis', 6660: 'IRC', 6661: 'IRC', 6662: 'IRC',
    6663: 'IRC', 6664: 'IRC', 6665: 'IRC', 6666: 'IRC',
    6667: 'IRC', 6668: 'IRC', 6669: 'IRC', 6670: 'IRC',
    6671: 'IRC', 6672: 'IRC', 6673: 'IRC', 6674: 'IRC',
    6675: 'IRC', 6676: 'IRC', 6677: 'IRC', 6678: 'IRC',
    6679: 'IRC', 6680: 'IRC', 6681: 'IRC', 6682: 'IRC',
    6683: 'IRC', 6684: 'IRC', 6685: 'IRC', 6686: 'IRC',
    6687: 'IRC', 6688: 'IRC', 6689: 'IRC', 6690: 'IRC',
    6691: 'IRC', 6692: 'IRC', 6693: 'IRC', 6694: 'IRC',
    6695: 'IRC', 6696: 'IRC', 6697: 'IRC', 6698: 'IRC',
    6699: 'IRC', 6881: 'BitTorrent', 6882: 'BitTorrent', 6883: 'BitTorrent',
    6884: 'BitTorrent', 6885: 'BitTorrent', 6886: 'BitTorrent', 6887: 'BitTorrent',
    6888: 'BitTorrent', 6889: 'BitTorrent', 6890: 'BitTorrent', 6891: 'BitTorrent',
    6892: 'BitTorrent', 6893: 'BitTorrent', 6894: 'BitTorrent', 6895: 'BitTorrent',
    6896: 'BitTorrent', 6897: 'BitTorrent', 6898: 'BitTorrent', 6899: 'BitTorrent',
    6900: 'BitTorrent', 6901: 'BitTorrent', 6902: 'BitTorrent', 6903: 'BitTorrent',
    6904: 'BitTorrent', 6905: 'BitTorrent', 6906: 'BitTorrent', 6907: 'BitTorrent',
    6908: 'BitTorrent', 6909: 'BitTorrent', 6910: 'BitTorrent', 6911: 'BitTorrent',
    6912: 'BitTorrent', 6913: 'BitTorrent', 6914: 'BitTorrent', 6915: 'BitTorrent',
    6916: 'BitTorrent', 6917: 'BitTorrent', 6918: 'BitTorrent', 6919: 'BitTorrent',
    6920: 'BitTorrent', 6921: 'BitTorrent', 6922: 'BitTorrent', 6923: 'BitTorrent',
    6924: 'BitTorrent', 6925: 'BitTorrent', 6926: 'BitTorrent', 6927: 'BitTorrent',
    6928: 'BitTorrent', 6929: 'BitTorrent', 6930: 'BitTorrent', 6931: 'BitTorrent',
    6932: 'BitTorrent', 6933: 'BitTorrent', 6934: 'BitTorrent', 6935: 'BitTorrent',
    6936: 'BitTorrent', 6937: 'BitTorrent', 6938: 'BitTorrent', 6939: 'BitTorrent',
    6940: 'BitTorrent', 6941: 'BitTorrent', 6942: 'BitTorrent', 6943: 'BitTorrent',
    6944: 'BitTorrent', 6945: 'BitTorrent', 6946: 'BitTorrent', 6947: 'BitTorrent',
    6948: 'BitTorrent', 6949: 'BitTorrent', 6950: 'BitTorrent', 6951: 'BitTorrent',
    6952: 'BitTorrent', 6953: 'BitTorrent', 6954: 'BitTorrent', 6955: 'BitTorrent',
    6956: 'BitTorrent', 6957: 'BitTorrent', 6958: 'BitTorrent', 6959: 'BitTorrent',
    6960: 'BitTorrent', 6961: 'BitTorrent', 6962: 'BitTorrent', 6963: 'BitTorrent',
    6964: 'BitTorrent', 6965: 'BitTorrent', 6966: 'BitTorrent', 6967: 'BitTorrent',
    6968: 'BitTorrent', 6969: 'BitTorrent', 6970: 'BitTorrent', 6971: 'BitTorrent',
    6972: 'BitTorrent', 6973: 'BitTorrent', 6974: 'BitTorrent', 6975: 'BitTorrent',
    6976: 'BitTorrent', 6977: 'BitTorrent', 6978: 'BitTorrent', 6979: 'BitTorrent',
    6980: 'BitTorrent', 6981: 'BitTorrent', 6982: 'BitTorrent', 6983: 'BitTorrent',
    6984: 'BitTorrent', 6985: 'BitTorrent', 6986: 'BitTorrent', 6987: 'BitTorrent',
    6988: 'BitTorrent', 6989: 'BitTorrent', 6990: 'BitTorrent', 6991: 'BitTorrent',
    6992: 'BitTorrent', 6993: 'BitTorrent', 6994: 'BitTorrent', 6995: 'BitTorrent',
    6996: 'BitTorrent', 6997: 'BitTorrent', 6998: 'BitTorrent', 6999: 'BitTorrent',
    7000: 'BitTorrent', 7001: 'BitTorrent', 7002: 'BitTorrent', 7003: 'BitTorrent',
    7004: 'BitTorrent', 7005: 'BitTorrent', 7006: 'BitTorrent', 7007: 'BitTorrent',
    8000: 'HTTP-Alt', 8001: 'HTTP-Alt', 8002: 'HTTP-Alt', 8003: 'HTTP-Alt',
    8004: 'HTTP-Alt', 8005: 'HTTP-Alt', 8006: 'HTTP-Alt', 8007: 'HTTP-Alt',
    8008: 'HTTP-Alt', 8009: 'AJP', 8010: 'HTTP-Alt', 8080: 'HTTP-Alt',
    8081: 'HTTP-Alt', 8082: 'HTTP-Alt', 8083: 'HTTP-Alt', 8084: 'HTTP-Alt',
    8085: 'HTTP-Alt', 8086: 'HTTP-Alt', 8087: 'HTTP-Alt', 8088: 'HTTP-Alt',
    8089: 'HTTP-Alt', 8090: 'HTTP-Alt', 8181: 'HTTP-Alt', 8443: 'HTTPS-Alt',
    8888: 'HTTP-Alt', 9000: 'PHP-FPM', 9001: 'PHP-FPM', 9002: 'PHP-FPM',
    9003: 'PHP-FPM', 9004: 'PHP-FPM', 9005: 'PHP-FPM', 9006: 'PHP-FPM',
    9007: 'PHP-FPM', 9008: 'PHP-FPM', 9009: 'PHP-FPM', 9010: 'PHP-FPM',
    9090: 'WebLogic', 9100: 'PDL', 9101: 'PDL', 9102: 'PDL',
    9103: 'PDL', 9104: 'PDL', 9105: 'PDL', 9106: 'PDL',
    9107: 'PDL', 9108: 'PDL', 9109: 'PDL', 9110: 'PDL',
    9111: 'PDL', 9112: 'PDL', 9113: 'PDL', 9114: 'PDL',
    9115: 'PDL', 9116: 'PDL', 9117: 'PDL', 9118: 'PDL',
    9119: 'PDL', 9120: 'PDL', 9121: 'PDL', 9122: 'PDL',
    9123: 'PDL', 9124: 'PDL', 9125: 'PDL', 9126: 'PDL',
    9127: 'PDL', 9128: 'PDL', 9129: 'PDL', 9130: 'PDL',
    9131: 'PDL', 9132: 'PDL', 9133: 'PDL', 9134: 'PDL',
    9135: 'PDL', 9136: 'PDL', 9137: 'PDL', 9138: 'PDL',
    9139: 'PDL', 9140: 'PDL', 9200: 'Elasticsearch', 9300: 'Elasticsearch',
    9418: 'Git', 11211: 'Memcached', 27017: 'MongoDB', 27018: 'MongoDB',
    27019: 'MongoDB', 28017: 'MongoDB', 5000: 'Docker', 5001: 'Docker-TLS'
}

@dataclass
class ScanResult:
    """Data class for scan results"""
    port: int
    service: str
    banner: Optional[str] = None
    protocol: str = 'tcp'

class PortScanner:
    """Enhanced port scanner with better performance and features"""
    
    def __init__(self, target, start_port, end_port, timeout=0.3, max_workers=500, 
                 enable_banner_grab=False, scan_delay=0):
        self.target = target
        self.start_port = start_port
        self.end_port = end_port
        self.timeout = timeout
        self.max_workers = max_workers
        self.enable_banner_grab = enable_banner_grab
        self.scan_delay = scan_delay
        self._stop_event = threading.Event()
        
        self.total_ports = max(0, end_port - start_port + 1)
        self.scanned_count = 0
        self.open_ports: List[ScanResult] = []
        self._lock = threading.Lock()
        self.result_queue = queue.Queue()
        
    def stop(self):
        """Stop the scan gracefully"""
        self._stop_event.set()
        
    def resolve_target(self) -> Tuple[str, str]:
        """Resolve target to IP and hostname"""
        try:
            ip = socket.gethostbyname(self.target)
            try:
                hostname, _, _ = socket.gethostbyaddr(ip)
                return ip, hostname
            except:
                return ip, self.target
        except socket.gaierror as e:
            raise ValueError(f"Could not resolve hostname: {e}")
            
    def grab_banner(self, port: int) -> Optional[str]:
        """Attempt to grab service banner"""
        if not self.enable_banner_grab:
            return None
            
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(self.timeout)
            s.connect((self.target, port))
            
            # Send appropriate probe based on port
            if port in [80, 8080, 8000, 8888, 8443]:
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
            elif port == 21:  # FTP
                pass  # Banner sent on connect
            elif port == 25:  # SMTP
                s.send(b"EHLO scanner.local\r\n")
            elif port == 110:  # POP3
                pass  # Banner sent on connect
            elif port == 143:  # IMAP
                pass  # Banner sent on connect
            elif port == 443:  # HTTPS
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
            else:
                s.send(b"\r\n\r\n")
                
            banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
            s.close()
            return banner if banner and len(banner) < 200 else None
        except:
            return None
            
    def _scan_port(self, port):
        """Scan a single port"""
        if self._stop_event.is_set():
            return
            
        try:
            # Create socket
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(self.timeout)
            
            # Try to connect
            result = s.connect_ex((self.target, port))
            
            if result == 0:  # Port is open
                service = COMMON_PORTS.get(port, 'Unknown')
                banner = self.grab_banner(port) if self.enable_banner_grab else None
                
                scan_result = ScanResult(port=port, service=service, banner=banner)
                
                with self._lock:
                    self.open_ports.append(scan_result)
                    
                self.result_queue.put(('open', port, service, banner))
                
            s.close()
            
        except socket.error as e:
            # Common errors that don't need to be reported
            if e.errno not in [10054, 10061, 10060, 10065]:
                self.result_queue.put(('error', port, str(e)))
        except Exception as e:
            self.result_queue.put(('error', port, str(e)))
        finally:
            with self._lock:
                self.scanned_count += 1
            self.result_queue.put(('progress', self.scanned_count, self.total_ports))
            
    def run(self):
        """Run the scan with thread pool"""
        # Use threading.BoundedSemaphore to limit concurrent threads
        sem = threading.BoundedSemaphore(self.max_workers)
        threads = []
        
        # Create and start threads
        for port in range(self.start_port, self.end_port + 1):
            if self._stop_event.is_set():
                break
                
            sem.acquire()
            t = threading.Thread(target=self._worker_wrapper, args=(sem, port), daemon=True)
            threads.append(t)
            t.start()
            
            # Small delay between starting threads if specified
            if self.scan_delay > 0:
                time.sleep(self.scan_delay / 1000)  # Convert ms to seconds
                
        # Wait for all threads to complete
        for t in threads:
            t.join()
            
        # Signal completion
        self.result_queue.put(('done', len(self.open_ports), None))
        
    def _worker_wrapper(self, sem, port):
        """Wrapper to ensure semaphore is released"""
        try:
            self._scan_port(port)
        except Exception as e:
            print(f"Error scanning port {port}: {e}")
        finally:
            sem.release()

class ScannerGUI(tk.Tk):
    """Enhanced GUI with modern, attractive design"""
    
    def __init__(self):
        super().__init__()
        
        # Window configuration
        self.title("🔍 Advanced Network Port Scanner")
        self.geometry("1100x750")
        self.minsize(900, 650)
        
        # Configure colors and styles
        self.colors = {
            'bg': '#2b2b2b',
            'fg': '#ffffff',
            'accent': '#4ec9b0',
            'success': '#6a9955',
            'error': '#f48771',
            'warning': '#dcdcaa',
            'info': '#9cdcfe',
            'dark': '#1e1e1e',
            'darker': '#252526',
            'light': '#3c3c3c'
        }
        
        # Variables
        self.scanner_thread = None
        self.scanner = None
        self.start_time = None
        self.poll_after_ms = 100
        self.scan_history = []
        
        # Configure styles
        self._configure_styles()
        
        # Build UI
        self._build_ui()
        self._center_window()
        
        # Bind keyboard shortcuts
        self.bind('<Control-n>', lambda e: self.clear_results())
        self.bind('<Control-s>', lambda e: self.save_results())
        self.bind('<Control-q>', lambda e: self.quit())
        
    def _configure_styles(self):
        """Configure custom styles for widgets"""
        self.style = ttk.Style()
        
        # Try to use a modern theme if available
        available_themes = self.style.theme_names()
        if 'vista' in available_themes:
            self.style.theme_use('vista')
        elif 'clam' in available_themes:
            self.style.theme_use('clam')
        
        # Configure colors for different states
        self.style.configure('Success.TLabel', foreground='#6a9955')
        self.style.configure('Error.TLabel', foreground='#f48771')
        self.style.configure('Accent.TButton', foreground='#4ec9b0')
        self.style.configure('Title.TLabel', font=('Segoe UI', 12, 'bold'))
        self.style.configure('Header.TLabel', font=('Segoe UI', 10, 'bold'))
        
    def _center_window(self):
        """Center window on screen"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
        
    def _create_tooltip(self, widget, text):
        """Create a tooltip for a widget"""
        def enter(event):
            x, y, _, _ = widget.bbox("insert")
            x += widget.winfo_rootx() + 25
            y += widget.winfo_rooty() + 25
            
            self.tooltip = tk.Toplevel(widget)
            self.tooltip.wm_overrideredirect(True)
            self.tooltip.wm_geometry(f"+{x}+{y}")
            
            label = tk.Label(self.tooltip, text=text, background="#ffffe0", 
                           relief="solid", borderwidth=1, padx=5, pady=2)
            label.pack()
            
        def leave(event):
            if hasattr(self, 'tooltip'):
                self.tooltip.destroy()
                
        widget.bind('<Enter>', enter)
        widget.bind('<Leave>', leave)
        
    def _build_ui(self):
        """Build the attractive user interface"""
        
        # Configure main window background
        self.configure(bg=self.colors['bg'])
        
        # Main container with padding
        main_frame = tk.Frame(self, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # ===== Header with title and icon =====
        header_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        header_frame.pack(fill=tk.X, pady=(0, 15))
        
        title_label = tk.Label(header_frame, text="🌐 Advanced Network Port Scanner", 
                              font=('Segoe UI', 18, 'bold'),
                              fg=self.colors['accent'], bg=self.colors['bg'])
        title_label.pack(side=tk.LEFT)
        
        # Version badge
        version_label = tk.Label(header_frame, text="v2.0", 
                                font=('Segoe UI', 10),
                                fg=self.colors['light'], bg=self.colors['bg'])
        version_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # ===== Scan Settings Card =====
        settings_frame = tk.Frame(main_frame, bg=self.colors['darker'], 
                                 relief=tk.FLAT, bd=1)
        settings_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Settings header
        settings_header = tk.Frame(settings_frame, bg=self.colors['dark'], height=35)
        settings_header.pack(fill=tk.X)
        settings_header.pack_propagate(False)
        
        tk.Label(settings_header, text="⚙️ Scan Configuration", 
                font=('Segoe UI', 11, 'bold'),
                fg=self.colors['fg'], bg=self.colors['dark']).pack(side=tk.LEFT, padx=10)
        
        # Settings content
        settings_content = tk.Frame(settings_frame, bg=self.colors['darker'], padx=15, pady=15)
        settings_content.pack(fill=tk.X)
        
        # Target row
        target_frame = tk.Frame(settings_content, bg=self.colors['darker'])
        target_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(target_frame, text="🎯 Target:", font=('Segoe UI', 10),
                fg=self.colors['fg'], bg=self.colors['darker'], width=12, anchor='w').pack(side=tk.LEFT)
        
        self.ent_target = tk.Entry(target_frame, font=('Segoe UI', 10),
                                  bg=self.colors['dark'], fg=self.colors['fg'],
                                  insertbackground=self.colors['fg'],
                                  relief=tk.FLAT, bd=2, width=30)
        self.ent_target.pack(side=tk.LEFT, padx=5)
        self.ent_target.insert(0, "localhost")
        self.ent_target.focus()
        self._create_tooltip(self.ent_target, "Enter IP address or hostname (e.g., 192.168.1.1 or google.com)")
        
        # Port range row
        port_frame = tk.Frame(settings_content, bg=self.colors['darker'])
        port_frame.pack(fill=tk.X, pady=5)
        
        tk.Label(port_frame, text="🔌 Port Range:", font=('Segoe UI', 10),
                fg=self.colors['fg'], bg=self.colors['darker'], width=12, anchor='w').pack(side=tk.LEFT)
        
        self.ent_start = tk.Entry(port_frame, font=('Segoe UI', 10),
                                 bg=self.colors['dark'], fg=self.colors['fg'],
                                 insertbackground=self.colors['fg'],
                                 relief=tk.FLAT, bd=2, width=8)
        self.ent_start.pack(side=tk.LEFT, padx=5)
        self.ent_start.insert(0, "1")
        
        tk.Label(port_frame, text="to", font=('Segoe UI', 10),
                fg=self.colors['fg'], bg=self.colors['darker']).pack(side=tk.LEFT, padx=5)
        
        self.ent_end = tk.Entry(port_frame, font=('Segoe UI', 10),
                               bg=self.colors['dark'], fg=self.colors['fg'],
                               insertbackground=self.colors['fg'],
                               relief=tk.FLAT, bd=2, width=8)
        self.ent_end.pack(side=tk.LEFT, padx=5)
        self.ent_end.insert(0, "1024")
        
        # Quick presets
        tk.Label(port_frame, text="Quick:", font=('Segoe UI', 10),
                fg=self.colors['fg'], bg=self.colors['darker']).pack(side=tk.LEFT, padx=(20, 5))
        
        def create_preset_button(text, start, end, color):
            btn = tk.Button(port_frame, text=text, font=('Segoe UI', 9, 'bold'),
                          bg=color, fg='white', relief=tk.FLAT, bd=0,
                          activebackground=self.colors['accent'],
                          activeforeground='white',
                          cursor='hand2',
                          command=lambda: self._set_port_range(start, end))
            btn.pack(side=tk.LEFT, padx=2)
            self._create_tooltip(btn, f"Set port range to {start}-{end}")
            return btn
        
        create_preset_button("Common", 1, 1024, '#569cd6')
        create_preset_button("Extended", 1, 10000, '#4ec9b0')
        create_preset_button("All", 1, 65535, '#ce9178')
        
        # Advanced options row
        advanced_frame = tk.Frame(settings_content, bg=self.colors['darker'])
        advanced_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(advanced_frame, text="⚡ Advanced:", font=('Segoe UI', 10),
                fg=self.colors['fg'], bg=self.colors['darker'], width=12, anchor='w').pack(side=tk.LEFT)
        
        # Timeout
        tk.Label(advanced_frame, text="Timeout (s):", font=('Segoe UI', 9),
                fg=self.colors['fg'], bg=self.colors['darker']).pack(side=tk.LEFT, padx=(0, 2))
        
        self.ent_timeout = tk.Entry(advanced_frame, font=('Segoe UI', 9),
                                   bg=self.colors['dark'], fg=self.colors['fg'],
                                   insertbackground=self.colors['fg'],
                                   relief=tk.FLAT, bd=2, width=6)
        self.ent_timeout.pack(side=tk.LEFT, padx=(0, 10))
        self.ent_timeout.insert(0, "0.5")
        
        # Threads
        tk.Label(advanced_frame, text="Threads:", font=('Segoe UI', 9),
                fg=self.colors['fg'], bg=self.colors['darker']).pack(side=tk.LEFT, padx=(0, 2))
        
        self.ent_threads = tk.Entry(advanced_frame, font=('Segoe UI', 9),
                                   bg=self.colors['dark'], fg=self.colors['fg'],
                                   insertbackground=self.colors['fg'],
                                   relief=tk.FLAT, bd=2, width=6)
        self.ent_threads.pack(side=tk.LEFT, padx=(0, 10))
        self.ent_threads.insert(0, "500")
        
        # Banner grabbing checkbox
        self.var_banner = tk.BooleanVar(value=False)
        banner_check = tk.Checkbutton(advanced_frame, text="📋 Grab Banners", 
                                     variable=self.var_banner,
                                     bg=self.colors['darker'], fg=self.colors['fg'],
                                     selectcolor=self.colors['dark'],
                                     activebackground=self.colors['darker'],
                                     activeforeground=self.colors['accent'],
                                     font=('Segoe UI', 9))
        banner_check.pack(side=tk.LEFT, padx=5)
        self._create_tooltip(banner_check, "Attempt to identify service versions")
        
        # Control buttons
        button_frame = tk.Frame(settings_content, bg=self.colors['darker'])
        button_frame.pack(fill=tk.X, pady=(15, 5))
        
        self.btn_start = tk.Button(button_frame, text="▶ Start Scan", 
                                  font=('Segoe UI', 11, 'bold'),
                                  bg='#4ec9b0', fg='white',
                                  activebackground='#3aa88a',
                                  activeforeground='white',
                                  relief=tk.FLAT, bd=0, padx=20, pady=8,
                                  cursor='hand2',
                                  command=self.start_scan)
        self.btn_start.pack(side=tk.LEFT, padx=5)
        self._create_tooltip(self.btn_start, "Start scanning (Ctrl+Enter)")
        
        self.btn_stop = tk.Button(button_frame, text="⏹ Stop", 
                                 font=('Segoe UI', 11, 'bold'),
                                 bg='#f48771', fg='white',
                                 activebackground='#d46a5a',
                                 activeforeground='white',
                                 relief=tk.FLAT, bd=0, padx=20, pady=8,
                                 cursor='hand2', state='disabled',
                                 command=self.stop_scan)
        self.btn_stop.pack(side=tk.LEFT, padx=5)
        self._create_tooltip(self.btn_stop, "Stop current scan")
        
        # ===== Progress Card =====
        progress_frame = tk.Frame(main_frame, bg=self.colors['darker'], 
                                 relief=tk.FLAT, bd=1)
        progress_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Progress header
        progress_header = tk.Frame(progress_frame, bg=self.colors['dark'], height=35)
        progress_header.pack(fill=tk.X)
        progress_header.pack_propagate(False)
        
        tk.Label(progress_header, text="📊 Scan Progress", 
                font=('Segoe UI', 11, 'bold'),
                fg=self.colors['fg'], bg=self.colors['dark']).pack(side=tk.LEFT, padx=10)
        
        # Progress content
        progress_content = tk.Frame(progress_frame, bg=self.colors['darker'], padx=15, pady=15)
        progress_content.pack(fill=tk.X)
        
        # Progress bar with custom styling
        progress_bar_frame = tk.Frame(progress_content, bg=self.colors['darker'])
        progress_bar_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.progress = ttk.Progressbar(progress_bar_frame, mode="determinate", length=400)
        self.progress.pack(fill=tk.X)
        
        # Status indicators
        status_frame = tk.Frame(progress_content, bg=self.colors['darker'])
        status_frame.pack(fill=tk.X)
        
        # Left side status
        left_status = tk.Frame(status_frame, bg=self.colors['darker'])
        left_status.pack(side=tk.LEFT)
        
        self.var_status = tk.StringVar(value="🟢 Ready")
        tk.Label(left_status, textvariable=self.var_status,
                font=('Segoe UI', 10),
                fg=self.colors['fg'], bg=self.colors['darker']).pack(side=tk.LEFT)
        
        # Right side stats
        right_status = tk.Frame(status_frame, bg=self.colors['darker'])
        right_status.pack(side=tk.RIGHT)
        
        self.var_elapsed = tk.StringVar(value="⏱️ 0.0s")
        tk.Label(right_status, textvariable=self.var_elapsed,
                font=('Segoe UI', 10),
                fg=self.colors['info'], bg=self.colors['darker']).pack(side=tk.LEFT, padx=10)
        
        self.var_ports_found = tk.StringVar(value="🔓 0 open")
        tk.Label(right_status, textvariable=self.var_ports_found,
                font=('Segoe UI', 10),
                fg=self.colors['success'], bg=self.colors['darker']).pack(side=tk.LEFT, padx=10)
        
        # ===== Results Card =====
        results_frame = tk.Frame(main_frame, bg=self.colors['darker'], 
                                relief=tk.FLAT, bd=1)
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Results header
        results_header = tk.Frame(results_frame, bg=self.colors['dark'], height=35)
        results_header.pack(fill=tk.X)
        results_header.pack_propagate(False)
        
        tk.Label(results_header, text="📋 Open Ports", 
                font=('Segoe UI', 11, 'bold'),
                fg=self.colors['fg'], bg=self.colors['dark']).pack(side=tk.LEFT, padx=10)
        
        # Results content
        results_content = tk.Frame(results_frame, bg=self.colors['darker'], padx=15, pady=15)
        results_content.pack(fill=tk.BOTH, expand=True)
        
        # Treeview for results with custom styling
        tree_frame = tk.Frame(results_content, bg=self.colors['darker'])
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create custom style for treeview
        style = ttk.Style()
        style.configure("Custom.Treeview", 
                       background=self.colors['dark'],
                       foreground=self.colors['fg'],
                       fieldbackground=self.colors['dark'],
                       borderwidth=0)
        style.configure("Custom.Treeview.Heading",
                       background=self.colors['light'],
                       foreground=self.colors['fg'],
                       relief="flat")
        style.map("Custom.Treeview",
                 background=[('selected', self.colors['accent'])])
        
        self.tree = ttk.Treeview(tree_frame, columns=('Port', 'Service', 'Banner'), 
                                 show='headings', height=15, style="Custom.Treeview")
        
        # Define headings with icons (using text only)
        self.tree.heading('Port', text='🔢 Port')
        self.tree.heading('Service', text='🔧 Service')
        self.tree.heading('Banner', text='📄 Banner')
        
        # Define column widths
        self.tree.column('Port', width=100, anchor='center')
        self.tree.column('Service', width=150, anchor='center')
        self.tree.column('Banner', width=500)
        
        # Scrollbars with styling
        vsb = tk.Scrollbar(tree_frame, orient="vertical", 
                          bg=self.colors['light'],
                          troughcolor=self.colors['dark'])
        hsb = tk.Scrollbar(tree_frame, orient="horizontal",
                          bg=self.colors['light'],
                          troughcolor=self.colors['dark'])
        
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        vsb.configure(command=self.tree.yview)
        hsb.configure(command=self.tree.xview)
        
        self.tree.grid(row=0, column=0, sticky=tk.NSEW)
        vsb.grid(row=0, column=1, sticky=tk.NS)
        hsb.grid(row=1, column=0, sticky=tk.EW)
        
        tree_frame.grid_columnconfigure(0, weight=1)
        tree_frame.grid_rowconfigure(0, weight=1)
        
        # ===== Bottom Action Bar =====
        action_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        action_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Left actions
        left_actions = tk.Frame(action_frame, bg=self.colors['bg'])
        left_actions.pack(side=tk.LEFT)
        
        def create_action_button(text, command, color):
            btn = tk.Button(left_actions, text=text, font=('Segoe UI', 9),
                          bg=self.colors['dark'], fg=color,
                          activebackground=self.colors['light'],
                          activeforeground=color,
                          relief=tk.FLAT, bd=0, padx=12, pady=5,
                          cursor='hand2',
                          command=command)
            btn.pack(side=tk.LEFT, padx=2)
            return btn
        
        create_action_button("🗑️ Clear", self.clear_results, self.colors['warning'])
        create_action_button("💾 Save TXT", self.save_results, self.colors['info'])
        
        # Right info
        right_info = tk.Frame(action_frame, bg=self.colors['bg'])
        right_info.pack(side=tk.RIGHT)
        
        tk.Label(right_info, text=f"📚 {len(COMMON_PORTS)} known services",
                font=('Segoe UI', 9),
                fg=self.colors['light'], bg=self.colors['bg']).pack(side=tk.RIGHT)
        
    def _set_port_range(self, start, end):
        """Set port range from quick buttons"""
        self.ent_start.delete(0, tk.END)
        self.ent_start.insert(0, str(start))
        self.ent_end.delete(0, tk.END)
        self.ent_end.insert(0, str(end))
        
    def validate_inputs(self) -> Tuple[bool, str]:
        """Validate all input fields"""
        target = self.ent_target.get().strip()
        if not target:
            return False, "Please enter a target IP or hostname"
            
        try:
            start_port = int(self.ent_start.get().strip())
            end_port = int(self.ent_end.get().strip())
        except ValueError:
            return False, "Ports must be integers"
            
        if not (1 <= start_port <= 65535 and 1 <= end_port <= 65535):
            return False, "Ports must be between 1 and 65535"
            
        if start_port > end_port:
            return False, "Start port must be less than or equal to end port"
            
        try:
            timeout = float(self.ent_timeout.get().strip())
            if timeout <= 0:
                return False, "Timeout must be positive"
        except ValueError:
            return False, "Timeout must be a number"
            
        try:
            max_threads = int(self.ent_threads.get().strip())
            if max_threads < 1:
                return False, "Thread count must be at least 1"
        except ValueError:
            return False, "Thread count must be an integer"
            
        return True, ""
        
    def start_scan(self):
        """Start the port scan"""
        # Validate inputs
        valid, message = self.validate_inputs()
        if not valid:
            messagebox.showerror("Input Error", message)
            return
            
        target = self.ent_target.get().strip()
        start_port = int(self.ent_start.get().strip())
        end_port = int(self.ent_end.get().strip())
        timeout = float(self.ent_timeout.get().strip())
        max_threads = int(self.ent_threads.get().strip())
        enable_banner = self.var_banner.get()
        
        # Create scanner
        self.scanner = PortScanner(
            target=target,
            start_port=start_port,
            end_port=end_port,
            timeout=timeout,
            max_workers=max_threads,
            enable_banner_grab=enable_banner
        )
        
        # Resolve target
        try:
            ip, hostname = self.scanner.resolve_target()
            self._add_to_history(f"Scanning {target} ({ip})")
        except Exception as e:
            messagebox.showerror("Resolution Error", str(e))
            return
            
        # Update UI state
        self.btn_start.configure(state="disabled", bg='#3c3c3c')
        self.btn_stop.configure(state="normal", bg='#f48771')
        self.clear_results()
        
        self.start_time = time.time()
        self.var_status.set("🟡 Scanning...")
        self.update_elapsed()
        
        # Start scan thread
        self.scanner_thread = threading.Thread(target=self.scanner.run, daemon=True)
        self.scanner_thread.start()
        
        # Start polling
        self.after(self.poll_after_ms, self.poll_results)
        
    def stop_scan(self):
        """Stop the current scan"""
        if self.scanner:
            self.scanner.stop()
            self.var_status.set("🔴 Stopping...")
            self.btn_stop.configure(state="disabled", bg='#3c3c3c')
            
    def clear_results(self):
        """Clear all results"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.var_ports_found.set("🔓 0 open")
        self.progress['value'] = 0
        self.var_status.set("🟢 Ready")
        self.var_elapsed.set("⏱️ 0.0s")
        self.start_time = None
        
    def save_results(self):
        """Save results to text file"""
        if not self.tree.get_children():
            messagebox.showinfo("Save Results", "No results to save")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write("🔍 Advanced Port Scanner Results\n")
                    f.write("=" * 60 + "\n")
                    f.write(f"Target: {self.ent_target.get()}\n")
                    f.write(f"Scan time: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("=" * 60 + "\n\n")
                    
                    for item in self.tree.get_children():
                        values = self.tree.item(item)['values']
                        f.write(f"Port {values[0]:5d} | {values[1]:15s} | {values[2]}\n")
                        
                messagebox.showinfo("✅ Saved", f"Results saved to {filename}")
            except Exception as e:
                messagebox.showerror("Save Error", str(e))
                
    def update_elapsed(self):
        """Update elapsed time display"""
        if self.start_time and "Scanning" in self.var_status.get():
            elapsed = time.time() - self.start_time
            self.var_elapsed.set(f"⏱️ {elapsed:.1f}s")
            self.after(200, self.update_elapsed)
            
    def poll_results(self):
        """Poll for scan results"""
        if not self.scanner:
            return
            
        # Process all available messages
        try:
            while True:
                msg_type, *data = self.scanner.result_queue.get_nowait()
                
                if msg_type == 'open':
                    port, service, banner = data
                    banner_text = banner if banner else ''
                    self.tree.insert('', tk.END, values=(port, service, banner_text))
                    self.var_ports_found.set(f"🔓 {len(self.tree.get_children())} open")
                    
                elif msg_type == 'progress':
                    scanned, total = data
                    self.progress['maximum'] = total
                    self.progress['value'] = scanned
                    self.var_status.set(f"🟡 Scanning... {scanned}/{total}")
                    
                elif msg_type == 'error':
                    port, error = data
                    # Don't show errors in GUI, just log them
                    print(f"Error scanning port {port}: {error}")
                    
                elif msg_type == 'done':
                    total_open = data[0]
                    self.var_status.set(f"✅ Completed - Found {total_open} open ports")
                    self.btn_start.configure(state="normal", bg='#4ec9b0')
                    self.btn_stop.configure(state="disabled", bg='#3c3c3c')
                    self.start_time = None
                    
        except queue.Empty:
            pass
            
        # Continue polling if scan is still running
        if self.scanner_thread and self.scanner_thread.is_alive():
            self.after(self.poll_after_ms, self.poll_results)
        else:
            # Scan completed or stopped
            if "Completed" not in self.var_status.get() and "Ready" not in self.var_status.get():
                total_open = len(self.tree.get_children())
                self.var_status.set(f"✅ Completed - Found {total_open} open ports")
            self.btn_start.configure(state="normal", bg='#4ec9b0')
            self.btn_stop.configure(state="disabled", bg='#3c3c3c')
            
    def _add_to_history(self, scan_info):
        """Add scan to history"""
        self.scan_history.append({
            'time': time.time(),
            'info': scan_info
        })

def main():
    """Main entry point"""
    # Windows console handling
    if sys.platform.startswith("win"):
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleMode(kernel32.GetStdHandle(-10), 7)
        except:
            pass
            
    # Create and run application
    app = ScannerGUI()
    app.mainloop()

if __name__ == "__main__":
    main()
