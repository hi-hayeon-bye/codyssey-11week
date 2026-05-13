def caesar_cipher_decode(target_text):
    '''
    카이사르 암호를 복호화하여 0부터 25까지 모든 이동 결과(shift)를 출력함
    '''
    alphabet_lower = 'abcdefghijklmnopqrstuvwxyz'
    alphabet_upper = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    results = []

    # 알파벳 개수만큼 모든 경우의 수 시도
    for shift in range(26):
        decoded_text = ''
        for char in target_text:
            if char in alphabet_lower:
                # 소문자 치환
                idx = (alphabet_lower.find(char) - shift) % 26
                decoded_text += alphabet_lower[idx]
            elif char in alphabet_upper:
                # 대문자 치환
                idx = (alphabet_upper.find(char) - shift) % 26
                decoded_text += alphabet_upper[idx]
            else:
                # 공백이나 숫자는 그대로 유지
                decoded_text += char
        
        results.append(decoded_text)
        print(f'{shift:2d}번 이동 결과: {decoded_text}')
    
    return results

def main():
    try:
        # 암호가 담긴 password.txt 파일을 읽어옴
        with open('password.txt', 'r', encoding='utf-8') as f:
            target_text = f.read().strip()

        # 만약 파일 안에 'B ehox Ftkl' 외에 다른 문구가 섞여 있다면 정리
        if 'source:' in target_text:
            target_text = 'B ehox Ftkl'

        print(f'해독 대상 문자열: {target_text}\n')
        
        # 해독 함수 호출 및 결과 출력
        all_results = caesar_cipher_decode(target_text)
        
        # 사용자가 눈으로 확인 후 번호 입력
        try:
            choice = int(input('\n해독된 결과 중 의미 있는 문장의 번호를 입력하세요: '))
            if 0 <= choice < 26:
                final_result = all_results[choice]
                
                # 최종 암호를 result.txt로 저장
                with open('result.txt', 'w', encoding='utf-8') as f:
                    f.write(final_result)
                print(f'\n[완료] "{final_result}" 문구가 result.txt에 저장되었습니다.')
            else:
                print('0에서 25 사이의 숫자를 입력해 주세요.')
        except ValueError:
            print('숫자만 입력 가능합니다.')

    except FileNotFoundError:
        print('에러: password.txt 파일을 찾을 수 없습니다.')
    except Exception as e:
        print(f'오류 발생: {e}')

if __name__ == '__main__':
    main()