def add(a, b):
	"""Return the sum of two numbers."""
	return a + b


def main():
	import sys

	# Try to read two numbers from command-line arguments
	if len(sys.argv) >= 3:
		try:
			a = float(sys.argv[1])
			b = float(sys.argv[2])
			result = add(a, b)
			# Print as int if both inputs were integers
			if a.is_integer() and b.is_integer():
				print(int(result))
			else:
				print(result)
			return
		except ValueError:
			print("Please provide numeric arguments.")

	# Fallback: prompt the user for input
	try:
		a = float(input("Enter first number: "))
		b = float(input("Enter second number: "))
		result = add(a, b)
		if result.is_integer():
			print(int(result))
		else:
			print(result)
	except Exception as e:
		print("Invalid input:", e)


if __name__ == "__main__":
	main()